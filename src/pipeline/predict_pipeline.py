"""
Prediction Pipeline Module
Handles model loading and prediction for Streamlit application
"""

import os
import sys
import pickle
import pandas as pd
import numpy as np
from src.exception_handling import CustomException


class PredictPipeline:
    """Pipeline for making predictions on new data"""
    
    def __init__(self):
        """Initialize prediction pipeline"""
        self.model = None
        self.preprocessor = None
        self.load_models()
    
    def load_models(self):
        """Load pre-trained model and preprocessor"""
        try:
            model_path = os.path.join('artifacts', 'model.pkl')
            preprocessor_path = os.path.join('artifacts', 'preprocessor.pkl')
            
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Model file not found at {model_path}")
            if not os.path.exists(preprocessor_path):
                raise FileNotFoundError(f"Preprocessor file not found at {preprocessor_path}")
            
            with open(model_path, 'rb') as f:
                self.model = pickle.load(f)
            
            with open(preprocessor_path, 'rb') as f:
                self.preprocessor = pickle.load(f)
                
            print("✓ Models loaded successfully")
            
        except Exception as e:
            raise CustomException(e, sys)
    
    def predict(self, input_data: pd.DataFrame) -> float:
        """
        Make prediction on input data
        
        Args:
            input_data: DataFrame with student features
            
        Returns:
            Predicted final exam score (clamped between 0-100)
        """
        try:
            if self.model is None or self.preprocessor is None:
                raise Exception("Models not loaded. Please ensure model files exist.")
            
            # Transform the input
            input_transformed = self.preprocessor.transform(input_data)
            
            # Make prediction
            prediction = self.model.predict(input_transformed)
            
            # Clamp prediction to valid exam score range (0-100)
            predicted_score = prediction[0]
            predicted_score = max(0, min(100, predicted_score))
            
            return predicted_score
        
        except Exception as e:
            raise CustomException(e, sys)


class CustomData:
    """Class to handle custom input data for predictions"""
    
    def __init__(self,
                 gender: str,
                 internet_access: str,
                 extracurricular_activities: str,
                 part_time_job: str,
                 study_time_hours: float,
                 attendance_percent: float,
                 sleep_hours: float,
                 previous_grade: float):
        """
        Initialize custom data with student features
        
        Args:
            gender: Student's gender (Male/Female)
            internet_access: Internet access availability (Yes/No)
            extracurricular_activities: Participation in activities (Yes/No)
            part_time_job: Has part-time job (Yes/No)
            study_time_hours: Weekly study hours
            attendance_percent: Attendance percentage
            sleep_hours: Hours of sleep per night
            previous_grade: Previous exam score
        """
        self.gender = gender.lower()
        self.internet_access = internet_access.lower()
        self.extracurricular_activities = extracurricular_activities.lower()
        self.part_time_job = part_time_job.lower()
        self.study_time_hours = study_time_hours
        self.attendance_percent = attendance_percent
        self.sleep_hours = sleep_hours
        self.previous_grade = previous_grade
    
    def get_data_as_dataframe(self) -> pd.DataFrame:
        """
        Convert custom data to DataFrame
        
        Returns:
            DataFrame with student features
        """
        data = {
            'gender': [self.gender],
            'internet_access': [self.internet_access],
            'extracurricular_activities': [self.extracurricular_activities],
            'part_time_job': [self.part_time_job],
            'study_time_hours': [self.study_time_hours],
            'attendance_percent': [self.attendance_percent],
            'sleep_hours': [self.sleep_hours],
            'previous_grade': [self.previous_grade]
        }
        
        return pd.DataFrame(data)


def make_prediction(custom_data: CustomData) -> dict:
    """
    Make prediction using custom data
    
    Args:
        custom_data: CustomData object with student information
        
    Returns:
        Dictionary with prediction result and metadata
    """
    try:
        pipeline = PredictPipeline()
        input_df = custom_data.get_data_as_dataframe()
        prediction = pipeline.predict(input_df)
        
        return {
            'success': True,
            'prediction': prediction,
            'message': f'Predicted score: {prediction:.2f}'
        }
    except Exception as e:
        return {
            'success': False,
            'prediction': None,
            'message': f'Error: {str(e)}'
        }
