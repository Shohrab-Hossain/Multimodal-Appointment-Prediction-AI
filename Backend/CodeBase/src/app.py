

from flask import Flask, g, make_response, jsonify, render_template
from dotenv import load_dotenv
from flask_cors import CORS
import os
import gc
import awsgi

# Load environment variables from a .env file
load_dotenv()

# import custom modules from custom package
from custom_packages.Appointment_Prediction.Model_Manager import ModelManager 


# Base directory of app.py
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Create Flask app with default static and template folders
app = Flask(__name__,
            static_url_path='/', 
            static_folder='static',
        )

# enable CORS (Cross-Origin Resource Sharing) for all origins
CORS(app, resources={r'/*': {'origins': '*'}})
app.config['CORS_HEADERS'] = 'Content-Type'
app.json.sort_keys = False
# load environment variables from a .env file


# Initialize ModelManager once
modelmanager = ModelManager()

# hot loading the ml model
modelmanager.load_model()


@app.before_request
def before_request():
    g.modelmanager = modelmanager



@app.route('/health-check', methods=['GET'])
def health_check():
    return make_response(jsonify({"status":"healthy"}), 200)

# import blueprints for routing (modular route handling)
from routes.appointment_prediction_routes import bp as appointment_prediction_bp
from routes.comment_generation_routes import bp as comment_generation_bp
from routes.catch_all_routes import bp as catch_all_bp

# define prefix for API routes
api_url_prefix = '/api'

# register blueprints with the app
app.register_blueprint(appointment_prediction_bp, url_prefix=api_url_prefix)
app.register_blueprint(comment_generation_bp, url_prefix=api_url_prefix)
app.register_blueprint(catch_all_bp)

@app.route('/', defaults={'path': ''})
@app.route('/<path>')
def render_app(path):
    return app.send_static_file('index.html')

@app.after_request
def run_gc_after_request(response):
    # Run garbage collection after the request is processed
    gc.collect()
    return response

# For local testing only
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)