

"""
Student Performance Prediction Application
Main Flask application for student performance prediction system
"""

import sys
import os
import numpy as np
import pandas as pd
from flask import Flask, request, render_template, jsonify
from sklearn.preprocessing import StandardScaler

# Import custom modules
from src.pipeline.predict_pipeline import PredictPipeline, CustomData
from src.exception_handling import CustomException
from src.logger import logging

# Initialize Flask application
application = Flask(__name__, template_folder='template')
app = application

# Configure application
app.config['JSON_SORT_KEYS'] = False


class StudentPredictionApp:
    """Main application class for student prediction system"""
    
    def __init__(self):
        """Initialize the application"""
        self.pipeline = None
        self.dataset = None
        self.load_resources()
    
    def load_resources(self):
        """Load model pipeline and dataset"""
        try:
            # Load prediction pipeline
            self.pipeline = PredictPipeline()
            
            # Load dataset for display
            dataset_path = os.path.join('src', 'data', 'student_performance_dataset.csv')
            if os.path.exists(dataset_path):
                self.dataset = pd.read_csv(dataset_path)
                logging.info("Dataset loaded successfully")
            else:
                logging.warning("Dataset file not found")
                
        except Exception as e:
            logging.error(f"Error loading resources: {str(e)}")
            self.pipeline = None


# Initialize app instance
student_app = StudentPredictionApp()


@app.route('/')
def index():
    """Home page route"""
    try:
        return render_template('index.html')
    except Exception as e:
        logging.error(f"Error rendering index: {str(e)}")
        return render_template('error.html', error=str(e)), 500


@app.route('/data')
def get_data():
    """Display dataset"""
    try:
        if student_app.dataset is not None:
            # Get first 10 rows for display
            data_preview = student_app.dataset.head(10).to_dict(orient='records')
            dataset_info = {
                'total_records': len(student_app.dataset),
                'total_columns': len(student_app.dataset.columns),
                'columns': list(student_app.dataset.columns),
                'preview': data_preview,
                'dtypes': dict(student_app.dataset.dtypes.astype(str))
            }
            return render_template('data.html', data=dataset_info)
        else:
            return render_template('error.html', error='Dataset not available'), 404
    except Exception as e:
        logging.error(f"Error loading data: {str(e)}")
        return render_template('error.html', error=str(e)), 500


@app.route('/predict', methods=['GET', 'POST'])
def predict_datapoint():
    """Prediction page and prediction logic"""
    try:
        if request.method == 'GET':
            return render_template('predict.html')
        
        elif request.method == 'POST':
            # Handle form submission
            if request.form:
                return handle_form_prediction(request.form)
            elif request.is_json:
                return handle_json_prediction(request.get_json())
            
    except Exception as e:
        logging.error(f"Error in prediction: {str(e)}")
        return render_template('error.html', error=str(e)), 500


def handle_form_prediction(form_data):
    """Handle prediction from form submission"""
    try:
        # Extract and validate form data
        custom_data = CustomData(
            gender=form_data.get('gender', ''),
            internet_access=form_data.get('internet_access', ''),
            extracurricular_activities=form_data.get('extracurricular_activities', ''),
            part_time_job=form_data.get('part_time_job', ''),
            study_time_hours=float(form_data.get('study_time_hours', 0)),
            attendance_percent=float(form_data.get('attendance_percent', 0)),
            sleep_hours=float(form_data.get('sleep_hours', 0)),
            previous_grade=float(form_data.get('previous_grade', 0))
        )
        
        # Make prediction
        predictions_df = custom_data.get_data_as_dataframe()
        predicted_score = student_app.pipeline.predict(predictions_df)
        
        # Prepare result
        result = {
            'predicted_score': round(predicted_score, 2),
            'input_data': custom_data.__dict__,
            'status': 'success'
        }
        
        return render_template('result.html', prediction=result)
        
    except Exception as e:
        logging.error(f"Error handling form prediction: {str(e)}")
        return render_template('error.html', error=str(e)), 500


def handle_json_prediction(json_data):
    """Handle prediction from JSON request"""
    try:
        custom_data = CustomData(
            gender=json_data.get('gender', ''),
            internet_access=json_data.get('internet_access', ''),
            extracurricular_activities=json_data.get('extracurricular_activities', ''),
            part_time_job=json_data.get('part_time_job', ''),
            study_time_hours=float(json_data.get('study_time_hours', 0)),
            attendance_percent=float(json_data.get('attendance_percent', 0)),
            sleep_hours=float(json_data.get('sleep_hours', 0)),
            previous_grade=float(json_data.get('previous_grade', 0))
        )
        
        predictions_df = custom_data.get_data_as_dataframe()
        predicted_score = student_app.pipeline.predict(predictions_df)
        
        return jsonify({
            'predicted_score': float(round(predicted_score, 2)),
            'status': 'success'
        })
        
    except Exception as e:
        logging.error(f"Error handling JSON prediction: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400


@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for predictions"""
    return handle_json_prediction(request.get_json())


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html', error='Page not found'), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('error.html', error='Internal server error'), 500


if __name__ == "__main__":
    # Run the application
    app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)