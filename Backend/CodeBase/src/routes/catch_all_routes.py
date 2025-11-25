# ------------------------------
# cathc all route
# ------------------------------

"""
    This module defines a catch-all route for handling requests that do not match any other defined routes in the Flask application.

    The route includes:
        - `/`<path:path>`: Handles all undefined routes by returning a 404 error response with a custom message.

    The module imports necessary libraries, sets up a Flask Blueprint, and defines the catch-all route logic,
    including the creation of a custom error response for undefined routes.
"""




# import Blueprint to create a modular route handler, and make_response for handling responses
from flask import Blueprint, make_response, jsonify

# create a Blueprint named 'catch_all' to handle routes that do not match any other routes
bp = Blueprint('catch_all', __name__)




# ---------------------------------------------------------
# Catch-all route for handling undefined routes
# ---------------------------------------------------------
@bp.route('/<path:path>')
def catch_all_route(path):
    # create a 404 error response with a custom message if the route is not found
    response = make_response(jsonify({'message': 'Page not found.'}), 404)
    
    # return the error response
    return response
