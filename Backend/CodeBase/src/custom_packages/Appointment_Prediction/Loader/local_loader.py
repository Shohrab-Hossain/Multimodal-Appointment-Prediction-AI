
"""
    local_loader Module

    Author: Shohrab Hossain

    Description
    -----------
        The `local_loader` module provides a unified interface for loading 
        serialized objects from the local filesystem. It automatically detects 
        the file type from the extension and deserializes it into a Python object. 
        This module is designed for machine learning pipelines and application 
        configurations, supporting common file formats such as pickle, joblib, 
        JSON, and PyTorch model files (.pt, .pth).

        By consolidating multiple loader functions into a single interface, it 
        simplifies workflows for loading pre-trained models, scalers, feature 
        transformers, configuration dictionaries, or any other serialized artifacts 
        needed during training or inference.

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
        - `load_file_from_local(sub_directory: str, object_path: str) -> object`  
          Loads and deserializes a file from the local filesystem based on its extension.
          Raises clear errors if the file is missing or the format is unsupported.

    Usage
    -----
        Typical use cases:

            - Loading pre-trained scalers or transformers
            - Reading configuration or settings files
            - Accessing locally saved ML artifacts
            - Retrieving model weights or metadata

    Example
    -------
        >>> scaler = load_file_from_local('models', 'standard_scaler.pkl')
        >>> print(type(scaler))
        <class 'sklearn.preprocessing.StandardScaler'>

        >>> config = load_file_from_local('configs', 'settings.json')
        >>> print(config)
        {'learning_rate': 0.01, 'batch_size': 32}

        >>> weights_file = load_file_from_local('Model', 'Transformer_FNN_model.pt')
        >>> import torch, io
        >>> weights = torch.load(weights_file, map_location='cpu')

    Notes
    -----
        - Ensure that `BASE_DIRECTORY` matches your project structure.
        - Dependencies: `os`, `pickle`, `joblib`, `json`, `io`, `torch` (for .pt/.pth usage).
        - Designed to provide a consistent, extensible loader for local ML artifacts.
"""




# import libraries
import os
import json
import pickle
import joblib

# import necessary ml libraries
from transformers import AutoTokenizer




# specify the sub-directory in the local file system
BASE_DIRECTORY = "assets/ml_memory"



# function to read scaler_feature from s3 bucket
def load_file_from_local(
        sub_directory: str,
        object_path: str
    ) -> object:
    
    """
        Load and deserialize a file (pickle, joblib, JSON, or PyTorch model) from the local filesystem.

        Automatically detects the file type from the extension:
            - .pkl / .pickle  → pickle
            - .joblib         → joblib
            - .json           → JSON
            - .pt / .pth      → PyTorch model weights (returned as io.BytesIO)

        Parameters
        ----------
            sub_directory : str
                The subdirectory within the local filesystem where the file is located.
                This is appended to the base directory (BASE_DIRECTORY).
            object_path : str
                The name or relative path of the file within the specified subdirectory.
                The file extension determines how it will be deserialized.

        Returns
        -------
            object
                The deserialized Python object (e.g., scaler, model, dictionary) 
                or io.BytesIO for PyTorch weights, ready for torch.load().

        Raises
        ------
            FileNotFoundError
                If the specified file does not exist.
            ValueError
                If the file extension is not supported.

        Example
        -------
            >>> scaler = load_file_from_local('models', 'standard_scaler.pkl')
            >>> print(type(scaler))
            <class 'sklearn.preprocessing.StandardScaler'>

            >>> config = load_file_from_local('configs', 'settings.json')
            >>> print(config)
            {'learning_rate': 0.01, 'batch_size': 32}

            >>> weights_file = load_file_from_local('Model', 'Transformer_FNN_model.pt')
            >>> import torch
            >>> weights = torch.load(weights_file, map_location='cpu')
    """

    # Construct full path
    file_path = os.path.join(BASE_DIRECTORY, sub_directory, object_path)

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"File not found: '{file_path}'. Ensure the path is correct."
        )

    lower_path = object_path.lower()

    # --- Pickle ---
    if lower_path.endswith((".pkl", ".pickle")):
        with open(file_path, "rb") as f:
            return pickle.load(f)

    # --- Joblib ---
    if lower_path.endswith(".joblib"):
        with open(file_path, "rb") as f:
            return joblib.load(f)

    # --- JSON ---
    if lower_path.endswith(".json"):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
        
    # --- PyTorch (.pt, .pth) ---
    if lower_path.endswith((".pt", ".pth")):
        import io
        with open(file_path, "rb") as f:
            # Read the raw bytes from the .pt/.pth file
            file_bytes = f.read()

            # Wrap in io.BytesIO so it behaves like a file object
            # This allows torch.load() to directly read from it
            # without needing to write to disk or manually create a BytesIO stream later
            return io.BytesIO(file_bytes)    

    # --- Unsupported file type ---
    supported = [".pkl", ".pickle", ".joblib", ".json", ".pt", ".pth"]
    raise ValueError(
        f"Unsupported file type for '{object_path}'. "
        f"Expected one of {supported}."
    )



def load_tokenizer_from_local() -> object:
    """
        Load the tokenizer from the specified directory.

        Parameters
        ----------
            model_specific_parent_directory : str
                The parent directory where the tokenizer is stored.

        Returns
        -------
            object
                The loaded tokenizer object.
    """

    # define tokenizer directory path
    tokenizer_dir_name = "tokenizer"
    tokenizer_parent_dir = "Artifacts"

    # construct the full tokenizer directory path
    tokenizer_dir_path = os.path.join(BASE_DIRECTORY, tokenizer_parent_dir, tokenizer_dir_name)

    # load the tokenizer
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_dir_path)

    return tokenizer

