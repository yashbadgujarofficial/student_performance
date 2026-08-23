import sys
import pandas as pd
import numpy as np
from dataclasses import dataclass
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.pipeline import Pipeline

from src.logger import logging
from src.exception_handling import CustomException
import os

from src.utils import save_object

@dataclass
class DataTransformationConfig:
    preprocessor_obj_file_path = os.path.join('artifacts','preprocessor.pkl')
    
class DataTransformation:
    def __init__(self):
        self.data_transformation_config = DataTransformationConfig()
    
    def get_datatransformation_object(self):
        try:
            Categorical_col = [
                'gender', 'internet_access',
                'extracurricular_activities', 'part_time_job',
            ]
            numerical_col = [
                'study_time_hours', 'attendance_percent', 'sleep_hours',
                'previous_grade',
            ]
            
            num_pipline = Pipeline(
                steps=[
                    ('imputer' ,SimpleImputer(strategy='median')),
                    ('scaler',StandardScaler())
                ]
            )
            
            col_pipline = Pipeline(steps=[
                ('inputer',SimpleImputer(strategy='most_frequent')),
                ('encoder', OneHotEncoder(handle_unknown='ignore'))
            ])
            
            preprocessor = ColumnTransformer([
                ('num_pipeline',num_pipline,numerical_col),
                ('col_pipeline',col_pipline,Categorical_col),
            ])
            
            return preprocessor
        except Exception as e:
            raise CustomException(e,sys)
        
        
    def initate_data_transformation(self,train_path,test_path):
        logging.info("hello")
        try:
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)
            
            logging.info(train_path)
            logging.info(test_path)
            
            delete_column = [
                'parental_education',
                'final_grade',
                'student_id',
            ]
            logging.info("Read data successfully in transformation")
            train_df = train_df.drop(columns=delete_column)
            test_df = test_df.drop(columns=delete_column)
            logging.info("Delete data successfully in transformation")
            
            preprocessing_obj = self.get_datatransformation_object()
            
            target_column_name = 'final_exam_score'
            if target_column_name not in train_df.columns:
                raise ValueError(f'Target column {target_column_name} not found in dataframe columns: {list(train_df.columns)}')
            
            drop_column = [target_column_name]
            input_feature_train_df = train_df.drop(columns=drop_column)
            target_feature_train_df = train_df[target_column_name]
            
            
            input_feature_test_df = test_df.drop(columns=drop_column)
            target_feature_test_df = test_df[target_column_name]

            logging.info('data Conver to feature and target')
            
            input_feature_train_arr = preprocessing_obj.fit_transform(input_feature_train_df)
            input_feature_test_arr = preprocessing_obj.transform(input_feature_test_df)
            
            logging.info('data preprocessing completed')
            
            train_arr = np.c_[input_feature_train_arr,np.array(target_feature_train_df)]
            test_arr = np.c_[input_feature_test_arr,np.array(target_feature_test_df)]
            
            logging.info('data concate back to normal')
            
            save_object(
                file_path=self.data_transformation_config.preprocessor_obj_file_path,
                obj=preprocessing_obj
            )
            
            logging.info("Object of preprocessing file is Created Successfully")
            
            
            return (
                train_arr,
                test_arr,
                self.data_transformation_config.preprocessor_obj_file_path
            )
            
        except Exception as e:
            logging.error(str(e))
            raise CustomException(e,sys)
        
        