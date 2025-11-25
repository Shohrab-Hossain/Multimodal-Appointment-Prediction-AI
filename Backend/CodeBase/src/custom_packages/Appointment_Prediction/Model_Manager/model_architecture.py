"""
    model_architecture Module

    Author: Shohrab Hossain

    Description:
    ------------
        This module provides functionality for .

    Classes:
    --------
        ModelManager:
            A class for managing and loading machine learning models from an S3 bucket.

            Attributes:
                model_parent_dir (str): The S3 directory where model files are stored (default is 'Models').
                model_name (str): The filename of the group model in S3.
                model (object): The loaded group model; initially set to None.
                model_last_modified (datetime or None): The last modified timestamp of the group model file..

            Methods:
                load_model(hot_loading: bool = False) -> object:
                    Loads the model from the S3 bucket. Constructs the file path using class attributes,
                    checks if the model is already loaded or outdated, and updates the model if necessary.

    Usage:
    ------
        Instantiate the ModelManager class and call its methods to load the required model. For example:

            >>> manager = ModelManager()
            >>> model = manager.load_model_group(hot_loading=True)

    Notes:
    ------
        Ensure that the S3 bucket paths and file details are correctly configured, that the utility functions 
        `get_last_modified` and `read_object` are properly implemented, and that AWS credentials are set up in your environment.
"""




# import necessary libraries
from typing import Any, Dict
import torch
import torch.nn as nn
import pytorch_lightning as pl
from transformers import AutoModel
from torchmetrics import MeanSquaredError, MeanAbsoluteError




# ==========================================================================================
#   Backbone Model Architecture 
# ==========================================================================================
class MultiModalRegressionModel(nn.Module):
    """
    Multimodal regression model: transformer + numeric + categorical embeddings + MLP.
    """
    def __init__(self, config: Dict[str, Any]):
        super().__init__()
        self.transformer = AutoModel.from_pretrained(config["transformer_model"])
        text_dim = self.transformer.config.hidden_size

        self.cat_embeddings = nn.ModuleList([
            nn.Embedding(vocab_size, emb_dim)
            for vocab_size, emb_dim in zip(config["categorical_dims"], config["categorical_embed_dims"])
        ])
        cat_dim = sum(config["categorical_embed_dims"])
        numeric_dim = len(config["numeric_columns"])

        self.regressor = nn.Sequential(
            nn.Linear(text_dim + numeric_dim + cat_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 1)
        )

    def forward(self, input_ids, attention_mask, numeric_features, categorical_features):
        outputs = self.transformer(input_ids=input_ids, attention_mask=attention_mask)
        cls_emb = outputs.last_hidden_state[:, 0, :]
        embedded = [emb_layer(categorical_features[:, i]) for i, emb_layer in enumerate(self.cat_embeddings)]
        cat_vec = torch.cat(embedded, dim=1) if embedded else torch.zeros((input_ids.size(0), 0), device=input_ids.device)
        combined = torch.cat([cls_emb, numeric_features, cat_vec], dim=1)
        out = self.regressor(combined)
        return out.squeeze(1)




# ==========================================================================================
#   Lightning Module Architecture 
# ==========================================================================================
class MultimodalLightningModule(pl.LightningModule):
    """
    Lightning wrapper for training, validation, and test steps.
    """
    def __init__(self, model, lr=1e-4, weight_decay=1e-5):
        super().__init__()
        self.model = model
        self.save_hyperparameters(ignore=["model"])

        # Metrics
        self.train_mse = MeanSquaredError()
        self.val_mse = MeanSquaredError()
        self.train_mae = MeanAbsoluteError()
        self.val_mae = MeanAbsoluteError()

    def forward(self, batch):
        return self.model(
            input_ids=batch["text"]["input_ids"],
            attention_mask=batch["text"]["attention_mask"],
            numeric_features=batch["numeric_features"],
            categorical_features=batch["categorical_features"]
        )

    def training_step(self, batch, batch_idx):
        preds = self(batch)
        loss = nn.functional.mse_loss(preds, batch["label"])
        self.train_mse.update(preds, batch["label"])
        self.train_mae.update(preds, batch["label"])
        self.log("train_loss", loss, prog_bar=True)
        return loss

    def on_train_epoch_end(self):
        self.log("train_mse", self.train_mse.compute())
        self.log("train_mae", self.train_mae.compute())
        self.train_mse.reset()
        self.train_mae.reset()

    def validation_step(self, batch, batch_idx):
        preds = self(batch)
        loss = nn.functional.mse_loss(preds, batch["label"])
        self.val_mse.update(preds, batch["label"])
        self.val_mae.update(preds, batch["label"])
        self.log("val_loss", loss, prog_bar=True)
        return loss

    def on_validation_epoch_end(self):
        self.log("val_mse", self.val_mse.compute())
        self.log("val_mae", self.val_mae.compute())
        self.val_mse.reset()
        self.val_mae.reset()

    def configure_optimizers(self):
        optimizer = torch.optim.AdamW(self.parameters(), lr=self.hparams.lr, weight_decay=self.hparams.weight_decay)
        scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode="min", patience=2, factor=0.5)
        return {"optimizer": optimizer, "lr_scheduler": {"scheduler": scheduler, "monitor": "val_loss"}}