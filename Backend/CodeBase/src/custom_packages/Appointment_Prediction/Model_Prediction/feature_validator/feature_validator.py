
"""
	feature_validator Module

	Author: Shohrab Hossain

	Description:
	------------
        The `feature_validator` module provides functionality to validate input
        features for the appointment API. It ensures that all required fields
        are present and correctly typed before data is processed by the prediction
        pipeline or suggestion generator. This is essential for robust API handling
        and preventing runtime errors due to invalid or missing data.

	Key Features:
	-------------
	    - Checks for the presence of all required fields in input data.
	    - Validates the data type of each input feature.
	    - Raises descriptive exceptions for missing fields or type mismatches.
	    - Returns a confirmation when all validations pass.

	Functions:
	----------
	    - `validate_input_features(input_data: dict) -> bool`:
	        Validates an input dictionary for required keys and correct types.
	        Returns True if all checks pass, otherwise raises KeyError or TypeError.

	Usage:
	------
	    The module is typically used at the start of API endpoints to ensure that
	    incoming requests contain valid and correctly typed data before passing
	    it to prediction or suggestion pipelines.

	Example:
	--------
	    >>> input_data = {
	    ...     "age": 76,
	    ...     "slot_time": "Evening",
	    ...     "concern": "Pain",
	    ...     "submitted_comment": "Severe tooth pain since yesterday"
	    ... }
	    >>> validate_input_features(input_data)
	    True

	Notes:
	------
	    - This module does not modify the input data; it only validates it.
	    - Designed to integrate seamlessly with Flask, FastAPI, Django, and other
	      backend frameworks.
	    - The function raises clear exceptions to support automated error handling
	      in API workflows.
"""




# import necessary ml libraries
import os




# suggestion generator function
def validate_input_features(
        input_data: dict
    ) -> bool:

    """
        Validate input data for the appointment API.

        This function checks:
            - That all required fields are present in the input dictionary.
            - That each field has the correct data type.
            - Raises an exception if a field is missing or has an incorrect type.

        Parameters
        ----------
            input_data : dict
                The JSON payload received from the API.

        Returns
        -------
            bool
                Returns True if all validations pass.

        Raises
        ------
            KeyError
                If a required field is missing.
            TypeError
                If a field has an incorrect data type.

        Example
        -------
            >>> input_data = {
            ...     "age": 76,
            ...     "slot_time": "Evening",
            ...     "concern": "Pain",
            ...     "submitted_comment": "Severe tooth pain since yesterday"
            ... }
            >>> validate_appointment_input(input_data)
            True
    """
    required_fields = {
        "age": int,
        "slot_time": str,
        "concern": str,
        "submitted_comment": str
    }

    for field, field_type in required_fields.items():
        if field not in input_data:
            raise KeyError(f"Missing required field: {field}")
        if not isinstance(input_data[field], field_type):
            raise TypeError(
                f"Incorrect type for field '{field}': expected {field_type.__name__}, got {type(input_data[field]).__name__}"
            )

    return True


