
"""
	data_processor Module

	Author: Shohrab Hossain

	Description:
	------------
	The `data_processor` module provides functionality for preprocessing, cleaning, 
	and preparing data for machine learning workflows. It supports structured 
	numeric, categorical, and text data, ensuring consistency and compatibility with 
	PyTorch datasets and multimodal models.

	This module includes functions to:
	    - Map and validate construction types.
	    - Process floor area and number of storeys.
	    - Validate and format date inputs.
	    - Extract and apply location and date-based factors.
	    - Prepare data for multimodal deep learning models using a PyTorch Dataset.

	Key Features:
	-------------
	    - Converts raw input data into structured dictionaries suitable for model input.
	    - Handles missing or invalid values with default settings.
	    - Integrates seamlessly with Hugging Face tokenizers for text encoding.
	    - Supports optional labels for supervised training.

	Classes:
	--------
	    - `SampleGenerator_SH`:
	        PyTorch Dataset for multimodal inputs (text, numeric, categorical) with optional labels.
	        Integrates Hugging Face tokenizers and prepares tensors for model consumption.
	        Useful for training and inference in supervised and inference-only settings.

	Functions:
	----------
	    - `data_processor(input_data: dict[str, str | int | float | None]) -> dict[str, int | float]`:
	        Preprocesses raw input data, handling missing values and mapping fields to proper types.

	    - `handle_main_construction(main_construction: str | None, mapper: dict[str, str]) -> str`:
	        Validates and maps the main construction type.

	    - `handle_floor_area(floor_area: str | int | None) -> int`:
	        Converts floor area to integer with default fallback.

	    - `handle_storeys(storeys: str | int | None) -> int`:
	        Converts number of storeys to integer with default fallback.

	    - `handle_date(given_date: str | int | pd.Timestamp | date | None) -> pd.Timestamp`:
	        Converts date inputs into pandas Timestamp objects, handling invalid formats.

	Usage:
	------
	    Typical usage involves preprocessing raw inputs for models or preparing data
	    batches via the `SampleGenerator_SH` dataset. This ensures that all numeric,
	    categorical, and text data are correctly formatted and tokenized before feeding
	    into training or inference pipelines.

	Example:
	--------
	    >>> from transformers import AutoTokenizer
	    >>> tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
	    >>> config = {
	    ...     "text_column": "text",
	    ...     "numeric_columns": ["age", "income"],
	    ...     "categorical_columns": ["gender", "region"],
	    ...     "label_column": "target",
	    ...     "max_length": 128
	    ... }
	    >>> dataset = SampleGenerator_SH(df, tokenizer, config)
	    >>> sample = dataset[0]
	    >>> print(sample["text"]["input_ids"].shape)
	    torch.Size([128])
	    >>> print(sample["numeric_features"].shape)
	    torch.Size([2])
	    >>> print(sample["categorical_features"].shape)
	    torch.Size([2])
	    >>> print(sample.get("label"))
	    tensor(0.0)

	Notes:
	------
	    - Ensure dependencies such as `pandas`, `numpy`, `torch`, and `transformers` are installed.
	    - Designed for multimodal ML pipelines with PyTorch and Hugging Face transformers.
	    - All functions and classes handle default values gracefully to avoid runtime errors.
"""





# import necessary ml libraries
import torch
import pandas as pd
import numpy as np
from torch.utils.data import Dataset
from typing import Dict, Any




# pyTorch Dataset
class SampleGenerator_SH(Dataset):
    """
        PyTorch Dataset for multimodal inputs: text, numeric, and categorical features.

        This dataset class is designed for models that take a combination of text, numeric, 
        and categorical inputs. It integrates a Hugging Face tokenizer for text encoding 
        and prepares tensors for numeric and categorical columns. It also supports optional 
        labels for supervised learning.

        Parameters
        ----------
            df : pd.DataFrame
                The input dataframe containing text, numeric, categorical columns and optionally labels.
            tokenizer : transformers.PreTrainedTokenizer
                A Hugging Face tokenizer used to tokenize the text column.
            config : dict
                A dictionary specifying column names and preprocessing options. Example keys:
                    - "text_column": str, name of the text column
                    - "numeric_columns": list of str, names of numeric feature columns
                    - "categorical_columns": list of str, names of categorical feature columns
                    - "label_column": str, name of the label column (optional)
                    - "max_length": int, maximum sequence length for text tokenization
            inference : bool, default=False
                If True, dataset returns inputs only (no labels). Useful for inference.

        Returns
        -------
            dict
                A dictionary containing:
                    - "text": dict with "input_ids" and "attention_mask" tensors
                    - "numeric_features": tensor of numeric features
                    - "categorical_features": tensor of categorical features
                    - "label": tensor of label (only if inference=False and label column exists)

        Example
        -------
            >>> from transformers import AutoTokenizer
            >>> tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
            >>> config = {
            ...     "text_column": "text",
            ...     "numeric_columns": ["age", "income"],
            ...     "categorical_columns": ["gender", "region"],
            ...     "label_column": "target",
            ...     "max_length": 128
            ... }
            >>> dataset = SampleGenerator_SH(df, tokenizer, config)
            >>> sample = dataset[0]
            >>> print(sample["text"]["input_ids"].shape)
            torch.Size([128])
            >>> print(sample["numeric_features"].shape)
            torch.Size([2])
            >>> print(sample["categorical_features"].shape)
            torch.Size([2])
            >>> print(sample["label"])
            tensor(0.0)
    """
    
    def __init__(self, df: pd.DataFrame, tokenizer, config: Dict[str, Any], inference=False):
        self.df = df.reset_index(drop=True)
        self.tokenizer = tokenizer
        self.config = config
        self.inference = inference

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx: int):
        """
            Retrieve a single sample from the dataset at the given index.

            This method prepares a multimodal input sample consisting of:

            1. **Text Features**:
                - The text from the specified text column is tokenized using the Hugging Face tokenizer.
                - Returns `input_ids` and `attention_mask` tensors of shape `[max_length]`.

            2. **Numeric Features**:
                - Extracts numeric columns specified in `config["numeric_columns"]`.
                - Converts values to a float32 tensor.

            3. **Categorical Features**:
                - Extracts categorical columns specified in `config["categorical_columns"]`.
                - Converts values to a long tensor.

            4. **Label (optional)**:
                - If `inference=False` and `config["label_column"]` exists in the DataFrame,
                the label is included as a float32 tensor.

            Parameters
            ----------
                idx : int
                    The index of the sample to retrieve.

            Returns
            -------
                dict
                    A dictionary containing:
                        - "text": dict with "input_ids" and "attention_mask" tensors
                        - "numeric_features": tensor of numeric values
                        - "categorical_features": tensor of categorical values
                        - "label": tensor of the label (only if `inference=False` and label column exists)

            Example
            -------
                >>> sample = dataset[0]
                >>> sample["text"]["input_ids"].shape
                torch.Size([128])
                >>> sample["numeric_features"].shape
                torch.Size([2])
                >>> sample["categorical_features"].shape
                torch.Size([2])
                >>> sample.get("label")  # returns None if inference=True
                tensor(0.0)
        """

        row = self.df.iloc[idx]
        # Tokenize text
        encoding = self.tokenizer(
            str(row[self.config["text_column"]]),
            truncation=True,
            padding="max_length",
            max_length=self.config.get("max_length", 128),
            return_tensors="pt"
        )
        input_ids = encoding["input_ids"].squeeze(0)
        attention_mask = encoding["attention_mask"].squeeze(0)

        # Numeric features
        numeric_values = row[self.config["numeric_columns"]].to_numpy(dtype=np.float32)
        numeric = torch.tensor(numeric_values, dtype=torch.float32)

        # Categorical features
        categorical_values = row[self.config["categorical_columns"]].to_numpy(dtype=np.int64)
        categorical = torch.tensor(categorical_values, dtype=torch.long)

        sample = {
            "text": {"input_ids": input_ids, "attention_mask": attention_mask},
            "numeric_features": numeric,
            "categorical_features": categorical
        }

        if not self.inference and self.config.get("label_column") in self.df.columns:
            sample["label"] = torch.tensor(row[self.config["label_column"]], dtype=torch.float32)

        return sample


