
"""
    s3_loader Module

    Author: Shohrab Hossain

    Description
    -----------
        The `s3_loader` module provides a unified interface for loading serialized
        objects directly from Amazon S3. It automatically detects the file type
        from the extension and deserializes it into a Python object. 

        This module is suitable for machine learning workflows and application
        configuration, supporting common file formats such as pickle, joblib, JSON,
        and PyTorch model files (.pt, .pth).

        By consolidating multiple loader functions into a single interface, it
        simplifies workflows for retrieving pre-trained models, scalers, feature
        transformers, configuration dictionaries, or any other artifacts required
        during training or inference.

    Supported File Types
    --------------------
        - **Pickle** (`.pkl`, `.pickle`)  
          General Python object serialization (e.g., fitted scalers or model components).

        - **Joblib** (`.joblib`)  
          Optimized for large numerical objects, commonly used for scikit-learn models and preprocessing utilities.

        - **JSON** (`.json`)  
          Structured configuration files, metadata, or other JSON data.

        - **PyTorch** (`.pt`, `.pth`)  
          Model weights saved with PyTorch. Returned as `io.BytesIO` ready for `torch.load()`.

    Function
    --------
        - `load_file_from_s3(bucket_name: str, object_key: str) -> object`  
          Retrieves a file from S3 and deserializes it based on its extension. Raises
          descriptive errors if the file type is unsupported or if deserialization fails.

    Usage
    -----
        Typical use cases:

            - Loading pre-trained scalers or transformers from S3
            - Reading configuration files for application settings
            - Accessing model weights or metadata
            - Retrieving serialized ML artifacts for inference or deployment

    Example
    -------
        >>> model = load_file_from_s3("ml-bucket", "models/random_forest.pkl")
        >>> print(type(model))
        <class 'sklearn.ensemble.RandomForestClassifier'>

        >>> config = load_file_from_s3("ml-bucket", "configs/settings.json")
        >>> print(config)
        {'learning_rate': 0.01, 'batch_size': 32}

        >>> weights_file = load_file_from_s3("ml-bucket", "Model/Transformer_FNN_model.pt")
        >>> import torch
        >>> weights = torch.load(weights_file, map_location='cpu')

    Notes
    -----
        - Ensure that your AWS environment is correctly configured with
          `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_REGION`.
        - Dependencies: `boto3`, `pickle`, `joblib`, `json`, `io`, `torch` (for .pt/.pth usage).
        - Designed to provide a consistent, extensible loader for S3-stored ML artifacts.
"""




# import libraries
import io
import json
import pickle
import joblib

# import custom modules from same package
from custom_packages.Appointment_Prediction.Connect_S3 import read_object




# function to read file from s3 bucket
def load_file_from_s3(
        bucket_name: str,
        object_key: str
    ) -> object:
    
    """
        Load and deserialize a file (pickle, joblib, JSON, or PyTorch model) from an S3 bucket.

        Automatically detects the file type from the extension:
            - .pkl / .pickle  → pickle
            - .joblib         → joblib
            - .json           → JSON
            - .pt / .pth      → PyTorch model weights (returned as io.BytesIO)

        Parameters
        ----------
            bucket_name : str
                The name of the S3 bucket where the file is stored.
            object_key : str
                The full key (path) of the object in the S3 bucket.

        Returns
        -------
            object
                Deserialized Python object (e.g., scaler, model, dictionary) 
                or io.BytesIO for PyTorch weights, ready for torch.load().

        Raises
        ------
            ValueError
                If the file extension is not supported.

        Example
        -------
            >>> model = load_file_from_s3("ml-bucket", "models/random_forest.pkl")
            >>> print(type(model))
            <class 'sklearn.ensemble.RandomForestClassifier'>

            >>> config = load_file_from_s3("ml-bucket", "configs/settings.json")
            >>> print(config)
            {'learning_rate': 0.01, 'batch_size': 32}

            >>> weights_file = load_file_from_s3("ml-bucket", "Model/Transformer_FNN_model.pt")
            >>> import torch
            >>> weights = torch.load(weights_file, map_location='cpu')
    """

    # Read raw bytes from S3
    object_bytes = read_object(
        bucket_name=bucket_name,
        object_key=object_key
    )

    lower_key = object_key.lower()

    # --- Pickle (.pkl / .pickle) ---
    if lower_key.endswith((".pkl", ".pickle")):
        return pickle.loads(object_bytes)

    # --- Joblib (.joblib) ---
    if lower_key.endswith(".joblib"):
        return joblib.load(io.BytesIO(object_bytes))

    # --- PyTorch (.pt / .pth) ---
    if lower_key.endswith((".pt", ".pth")):
        # Wrap bytes in io.BytesIO so torch.load() can read it like a file
        return io.BytesIO(object_bytes)

    # --- Unsupported Format ---
    supported = [".pkl", ".pickle", ".joblib", ".json", ".pt", ".pth"]
    raise ValueError(
        f"Unsupported file type for '{object_key}'. Expected one of {supported}."
    )