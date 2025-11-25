
"""
	prediction_pipeline.py Module

	Author: Shohrab Hossain

	Description:
	------------
        The `prediction_pipeline.py` module provides an end-to-end workflow for generating predictions 
        for multimodal machine learning models. It handles preprocessing, data transformation, 
        prediction execution, and result formatting, making it suitable for deployment pipelines 
        and automated inference for structured and text-based features.

	Key Features:
	-------------
        - Preprocessing:
            - Loads tokenizer and scalers from local storage.
            - Maps categorical features and scales numeric features.
            - Prepares data for PyTorch datasets and DataLoaders.

        - Prediction:
            - Runs a forward pass using a trained PyTorch model.
            - Supports CPU or GPU device execution.

        - Output:
            - Returns predictions in a dictionary format.
            - Supports rounding and optional post-processing.

	Classes:
	--------
        - None in this module (function-based).

	Functions:
	----------
        - `run_prediction_pipeline(input_data: dict, model: object, config: dict, device: str='cpu') -> dict`:
            Executes the full prediction pipeline, including preprocessing, dataset creation, model inference, 
            and returns structured prediction output.

	Usage:
	------
        This module is designed for use in multimodal ML pipelines where input data contains numeric, 
        categorical, and text features. It integrates seamlessly with Hugging Face tokenizers and PyTorch models. 
        Ensure all required resources (models, tokenizers, scalers) exist in their respective directories 
        before invoking the pipeline. Dependencies
"""




# import necessary libraries
import os
from typing import Dict

# import necessary ml libraries
import pandas as pd
import numpy as np
import torch
from torch.utils.data import DataLoader

# import custom modules from custom packages
from custom_packages.Appointment_Prediction import Loader
from .. import data_processor


def run_prediction_pipeline(
        input_data: dict,
        model: object, 
        config: dict,
        device: str = 'cpu'
    ) -> dict:

    """
        Run a full prediction pipeline for multimodal inputs using a trained model.

        This function handles preprocessing of input data, including:
            - Loading tokenizer and scaler from local storage
            - Mapping categorical features using provided mappings
            - Scaling numeric features
            - Preparing a PyTorch Dataset and DataLoader
            - Running a forward pass through the model on the specified device

        Parameters
        ----------
            input_data : dict
                A dictionary containing raw input values for numeric, categorical, and text features.
            model : object
                The trained PyTorch model used for inference.
            config : dict
                Configuration dictionary containing preprocessing info:
                    - "text_column": str, name of text column
                    - "numeric_columns": list of str, names of numeric feature columns
                    - "categorical_columns": list of str, names of categorical feature columns
                    - "categorical_mappings": dict, mapping values for categorical features
                    - "label_column": str (optional), name of label column
                    - "max_length": int, max token length for text
            device : str, default='cpu'
                The device for running the model ('cpu' or 'cuda').

        Returns
        -------
            dict
                A dictionary with the prediction result rounded to two decimal places. Example:
                    {"prediction": 12.34}

        Raises
        ------
            KeyError
                If required columns are missing in input_data or config.
            ValueError
                If numeric or categorical transformations fail.
            Exception
                For any unexpected errors during preprocessing or model inference.

        Example
        -------
            >>> input_data = {"text": "sample input", "age": 30, "gender": "M"}
            >>> pred = run_prediction_pipeline(input_data, model, config, device='cpu')
            >>> print(pred)
            12.34
    """


    
    
    # load tockenizer from local file system
    tokenizer = Loader.load_tokenizer_from_local()

    # load scaler from local file system
    scaler = Loader.load_file_from_local(
                    sub_directory="Artifacts",
                    object_path='scaler_features.joblib'
                )

    # dataframe from input data
    df = pd.DataFrame([input_data])

    # map categorical
    for col in config["categorical_columns"]:
        mapping = config["categorical_mappings"].get(col, {})
        df[col] = df[col].astype(str).map(lambda x: mapping.get(x, 0)).astype(np.int64)
    
    # scale numeric
    df[config["numeric_columns"]] = scaler.transform(df[config["numeric_columns"]])
    
    # dataset from data processor
    dataset = data_processor.SampleGenerator_SH(df, tokenizer, config, inference=True)
    
    # data loader from dataset
    loader = DataLoader(dataset, batch_size=1)

    # device configuration
    device_torch = torch.device(device)
    
    # load the model to device
    model.to(device_torch)

    # prediction
    with torch.no_grad():
        batch = next(iter(loader))
        batch = {k: (v.to(device_torch) if isinstance(v, torch.Tensor) else v) for k, v in batch.items()}
        pred = model(batch).item()

    return round(float(pred), 4)
