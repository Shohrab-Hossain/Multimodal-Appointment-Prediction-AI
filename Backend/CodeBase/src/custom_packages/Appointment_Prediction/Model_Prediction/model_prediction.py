
"""
    model_prediction Module

    Author: Shohrab Hossain

    Description:
    ------------
        The `model_prediction` module provides essential functionality for executing and analyzing predictions 
        using machine learning models. It encompasses the complete prediction pipeline, from preprocessing input 
        data to generating predictions and post-processing results. This module is vital for applying machine 
        learning models to real-world datasets and interpreting their outputs effectively.


    Functions:
    ----------
        - `predict(model_group: object, model_subgroup: object, input_data: dict) -> dict`:
            Executes the prediction process by validating input data, preprocessing it, making predictions using the 
            specified models, and post-processing the results. Returns a dictionary containing both the original input 
            data and predictions, structured with total predictions and predictions per square meter.

    Usage:
    ------
        The functions within this module are designed for applications that require prediction capabilities from machine learning models. 
        They ensure that predictions are accurate, relevant, and presented in a usable format. 
        Make sure that necessary dependencies, such as `pandas`, `numpy`, and any relevant machine learning libraries, 
        are installed and properly configured.
"""




# import necessary libraries
from flask import g

# import custom modules from custom packages
from . import prediction_pipeline
from .feature_validator import validate_input_features
from .suggestion_generator import generate_appointment_suggestion



# function to do prediction
def predict(
        input_data: dict
    ) -> dict:

    """
        Predict function for generating construction cost predictions using a trained machine learning model.

        This function orchestrates the full prediction workflow by:
            - Retrieving the trained model, configuration, and device from a global model manager (`g.modelmanager`)
            - Loading the model's tokenizer and any required scalers via the prediction pipeline
            - Preprocessing the input data:
                - Mapping categorical features according to the configuration
                - Scaling numeric features using pre-fitted scalers
            - Creating a PyTorch Dataset and DataLoader for batch inference
            - Running the model forward pass on the specified device (CPU or GPU)
            - Returning the final rounded prediction as a dictionary

        Parameters
        ----------
            input_data : dict
                A dictionary containing the input features needed for prediction.
                The structure should match the model's expected input, including all numeric,
                categorical, and text features as defined in the model configuration.

        Returns
        -------
            dict
                A dictionary containing the prediction result. The structure is:
                    {"prediction": float}
                The prediction value is rounded to two decimal places.

        Raises
        ------
            KeyError
                If required keys or columns are missing in `input_data` or model configuration.
            ValueError
                If preprocessing steps (e.g., scaling, mapping) fail due to incompatible input values.
            Exception
                For unexpected runtime errors during the prediction pipeline, such as device issues or model inference errors.

        Example
        -------
            >>> input_data = {
            ...     'text': "New residential building",
            ...     'age': 30,
            ...     'gender': "M",
            ...     'floor_area': 120
            ... }
            >>> result = predict(input_data)
            >>> print(result)
            {"prediction": 1250.50}

        Notes
        -----
            - The function relies on a globally accessible model manager (`g.modelmanager`) that provides:
                - The trained model via `load_model_group()`
                - The preprocessing configuration
                - The device (CPU or GPU) to run inference on
            - The actual prediction computation is delegated to `prediction_pipeline.run_prediction_pipeline()`.
            - Input preprocessing (tokenization, scaling, categorical mapping) occurs inside the pipeline.
            - Ensure that all dependent modules, such as `Loader`, `data_processor`, and `prediction_pipeline`, are properly implemented and available.
    """

    # validate the input features
    validate_input_features(input_data)
    
    # retrieve the model manager from the global context
    model_manager = g.modelmanager

    # acess the model from the model manager
    model = model_manager.load_model()

    # access the configuration from the model manager
    config = model_manager.config

    # access the device from the model manager
    device = model_manager.device

    # Run the prediction pipeline for new builds
    model_prediction = prediction_pipeline.run_prediction_pipeline(
                                input_data = input_data, 
                                model = model,
                                config = config,
                                device = device
                            )

    # convert the prediction to percentage
    prediction_percentage = model_prediction * 100

    # generate suggestion based on the prediction percentage
    suggestion = generate_appointment_suggestion(prediction_percentage)

    # prepare the result dictionary
    res = {
        "prediction": prediction_percentage,
        "label": suggestion["label"],
        "recommendation": suggestion["recommendation"]
    }
    
    # return the result
    return res



