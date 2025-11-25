# ------------------------------
# prediction route
# ------------------------------

"""
    This module defines routes for handling requests related to model predictions
    and information extraction within the Flask application.

    The routes include:
        - `/prediction`: Handles POST requests to perform model predictions using the provided input data.
        - `/load-model`: Handles POST requests to manually trigger the loading (hot-loading) of the machine learning model.

    The module imports necessary libraries and custom modules, sets up a Flask Blueprint,
    and defines the logic for each route, including error handling and response formatting.
"""



# import necessary libraries and modules for Flask application setup and configuration
from flask import Blueprint, g, request, jsonify, make_response
import json

# import custom modules from custom packages
from custom_packages.Appointment_Prediction.Model_Prediction import model_prediction



# create a Blueprint named 'prediction' to group routes related to predictions
bp = Blueprint('prediction', __name__)




# ---------------------------------------------------------
#  endpoint for model prediction
# ---------------------------------------------------------
@bp.route('/predict', methods=['POST'])
def prediction():
    if request.method == 'POST':
        # get json data from the request
        req_data = request.get_json()
        
        # extract input_data from the json payload
        input_data = req_data.get('input_data')
        
        # check if input_data is provided
        if input_data is None:
            # return an error response if input_data is missing
           return make_response(jsonify({'message': 'input_data is missing'}), 400)
        
        try:
            # -----------------------------
            # get the prediction
            # -----------------------------
            prediction = model_prediction.predict(input_data = input_data)

            # return the prediction result as a json response
            return make_response(jsonify(prediction), 200)
        
        except ValueError as ve:
            # Handle specific ValueError with a 400 Bad Request
            return make_response(jsonify({'message': str(ve)}), 400)

        except KeyError as ke:
            # Handle missing key errors with a 400 Bad Request
            return make_response(jsonify({'message': f"Missing key: {str(ke)}"}), 400)

        except TypeError as te:
            # Handle type errors with a 422 Unprocessable Entity
            return make_response(jsonify({'message': f"Type error: {str(te)}"}), 422)

        except FileNotFoundError as fnf:
            # Handle not found errors with a 404 Not Found
            return make_response(jsonify({'message': f"Resource not found: {str(fnf)}"}), 404)

        except RuntimeError as re:
            # Handle runtime errors with a 500 Internal Server Error
            return make_response(jsonify({'message': f"Runtime error occurred: {str(re)}"}), 500)

        except Exception as err:
            # Handle any other exceptions with a 500 Internal Server Error
            return make_response(jsonify({'message': 'An unexpected error occurred: ' + str(err)}), 500)
    
    else:
        # return an error response if the request method is not POST
        return make_response(jsonify({'message': 'Bad request: only POST method is allowed'}), 400)




# ---------------------------------------------------------
#  endpoint for load manualy (hot-loding)
# ---------------------------------------------------------
@bp.route('/load-model', methods=['POST'])
def load_model():
    if request.method == 'POST':
        try:
            # retrieve the model manager from the global context
            model_manager = g.model_manager

            # hot loading the ml model
            model_manager.load_model(hot_loading=True)

            # prepare a success message to return if the model was loaded successfully, with a 200 ok status code
            success_message = 'Model loaded successfully.'
            response = make_response(jsonify({'message': success_message}), 200)

        except Exception as e:
            # capture any exception that occurs during model loading, with a 500 internal server error status code
            error_message = str(e)
            response = make_response(jsonify({'error': error_message}), 500)

        return response
    
    else:
        # return an error response if the request method is not POST
        return make_response(jsonify({'message': 'bad request: only POST method is allowed'}), 400)