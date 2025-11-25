
"""
    model_manager Module

    Author: Shohrab Hossain

    Description:
    ------------
        This module provides functionality for managing and loading machine learning models stored in an Amazon S3 bucket.
        It ensures that the most up-to-date version of a model is loaded into the application by checking the model's last
        modified timestamp and updating the model if necessary. The module leverages utility functions (such as 
        `get_last_modified` and `read_object`) to retrieve model files from S3 and deserializes them using the `pickle` library.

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
import gc
import torch
from botocore.exceptions import ClientError

# import custom modules from same package
from .model_architecture import MultiModalRegressionModel, MultimodalLightningModule
from custom_packages.Appointment_Prediction.Connect_S3 import get_last_modified
from custom_packages.Appointment_Prediction.Loader import load_file_from_s3, load_file_from_local




# class to manage model versions
class ModelManager:

    """
        The ModelManager class is responsible for managing and loading machine learning models from an S3 bucket.
        It provides methods to load two different types of models ("group" and "subgroup") by checking if the model
        is already loaded or if a newer version is available on S3. The class uses custom utility functions, such as
        `get_last_modified` and `read_object`, to retrieve model files from the S3 bucket and then deserializes them using
        the `pickle` library. In case of retrieval errors (e.g., the model file is missing), the class raises a RuntimeError
        with a descriptive message.

        Attributes:
        ----------
            model_parent_dir : str
                The directory within the S3 bucket where model files are stored (default is 'Models').
            model_name : str
                The filename of the group model stored in the S3 bucket.
            model : object
                The loaded group model. Initially set to None.
            model_last_modified : datetime or None
                The last modified timestamp of the group model file. Initially set to None.

        Methods:
        --------
            load_model(hot_loading: bool = False) -> object
                Loads the model from the S3 bucket. It constructs the model file path using class attributes,
                checks whether the model is already loaded or if an updated version is available, and updates the model if needed.

        Usage:
        ------
            Instantiate the ModelManager class and call its methods to load the desired model. For example:

            >>> manager = ModelManager()
            >>> group_model = manager.load_model_group(hot_loading=True)

        Notes:
        ------
            Ensure that the S3 bucket path and file details are correctly configured and that the utility functions
            `get_last_modified` and `read_object` are properly implemented.
        """

    # Initialize the ModelManager class
    def __init__(self):
        self.model_parent_dir = 'Model'

        self.model_name = 'Transformer_FNN_model.pt'
        self.model = None
        self.model_last_modified = None

        self.config = None

        self.device = 'cpu'



    # Load the model from the S3 bucket
    def load_model(
            self,
            hot_loading: bool=False
        ) -> object :

        """
            Load the machine learning model from the S3 bucket.

            This method attempts to load the machine learning model from an S3 bucket. It constructs the model file path
            using class attributes, checks if the model is already loaded or if a newer version is available, and updates
            the model if necessary. The model is retrieved from S3 using the `read_object` function and deserialized with
            `pickle`.

            Parameters:
            -----------
                hot_loading : bool, optional
                    A flag indicating whether to force reload the model even if it is already loaded.
                    Defaults to False.

            Returns:
            --------
                object
                    The loaded machine learning model.

            Raises:
            -------
                ClientError:
                    If an error occurs while retrieving the model from S3 (e.g., a 404 error for a missing file or a 500 error
                    for other unexpected issues), a RuntimeError is raised with an appropriate message.

            Notes:
            ------
                Ensure that the `read_object` and `get_last_modified` functions are correctly implemented and that the S3 bucket
                path and file details (constructed from class attributes) are accurate.

            Example:
            --------
                Assuming you have an instance `model_handler` of the class containing this method and the relevant attributes set,
                you can load the model as follows:

                >>> model = model_handler.load_model_group(hot_loading=True)
                >>> if model is not None:
                ...     print("Model loaded successfully!")
                ... else:
                ...     print("Failed to load the model.")
        """

        # construct the path to the model file in the S3 bucket
        model_path = f"{self.model_parent_dir}/{self.model_name}"

        try:
            # # get the last modified timestamp of the model file from S3
            # last_modified = get_last_modified(
            #                         bucket_name = '', 
            #                         object_key = model_path
            #                     )

            # turning off aws s3 connection and loading from local storage
            last_modified = None
            
            # read the config file 
            self.config = load_config()

            # check if the model needs to be loaded (if it's not loaded, or if it's outdated)
            if (hot_loading) or (self.model is None) or (self.model_last_modified is None) or (last_modified > self.model_last_modified):

                # update model
                self.model = None

                # Run garbage collection after the request is processed
                gc.collect()


                # # -------------------------------------------------------------------------|
                # # load the model from the S3 bucket                                        |
                # # -------------------------------------------------------------------------|
                # weights_file = load_file_from_s3(
                #                         bucket_name = '',
                #                         object_key = model_path
                #                     )


                # -------------------------------------------------------------------------|
                # load the model weights from the local storage                            |
                # -------------------------------------------------------------------------|
                weights_file = load_file_from_local(
                                        sub_directory = '',
                                        object_path = model_path
                                    )
                

                # Load the PyTorch model weights
                model_weights = torch.load(weights_file, map_location=self.device)

                model_architecture = MultiModalRegressionModel(self.config)
                self.model = MultimodalLightningModule(model_architecture)

                self.model.load_state_dict(model_weights)
                self.model.eval()
                self.model.freeze()

                # update the last modified timestamp
                self.model_last_modified = last_modified
            else:
                pass

        except ClientError as e:
            # reset model to None if there's an error
            self.model = None

            # Handle specific error cases
            if e.response['Error']['Code'] == '404':
                # Raise a standard error with a specific message
                error_message = f"Error: The model - '{model_path}' was not found in the bucket."
            else:
                # Raise a standard error for unexpected cases
                error_message = f"Unexpected error: {e}"
            
            raise RuntimeError(error_message)

        # return the loaded model
        return self.model


def load_config():
    
    # # load the config file from the S3 bucket
    # config = load_file_from_s3(
    #     bucket_name = '',
    #     object_key = 'Artifacts/config.json'
    # )
    
    # load the config file from the local storage
    config = load_file_from_local(
        sub_directory='Artifacts',
        object_path='config.json'
    )

    return config