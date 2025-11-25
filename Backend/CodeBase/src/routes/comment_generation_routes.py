# ------------------------------
# comment generation  route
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
from custom_packages.Openai_Handler import openai_handler



# create a Blueprint named 'generate_comment'
bp = Blueprint('generate_comment', __name__)




# ---------------------------------------------------------
#  endpoint for model prediction
# ---------------------------------------------------------
@bp.route('/generate-comment', methods=['POST'])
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
            # generate comment
            # -----------------------------
            # Extract hints from input_data, default to empty string if not provided
            hints = input_data.get("hints", "")
            
            comment = openai_handler.generate_comment(hints = hints)

            # return the prediction result as a json response
            return make_response(jsonify(comment), 200)
        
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

