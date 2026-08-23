import os
import sys
from dataclasses import dataclass

from catboost import CatBoostRegressor
from sklearn.ensemble import (
    AdaBoostRegressor,
    GradientBoostingRegressor,
    RandomForestRegressor,
)
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.neighbors import KNeighborsRegressor
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

from src.exception_handling import CustomException
from src.logger import logging

from src.utils import evaluate_models, save_object


@dataclass
class ModelTrainerConfig:
    trained_model_file_path = os.path.join("artifacts","model.pkl")
    
class ModelTrainer:
    def __init__(self):
        self.model_trainer_config = ModelTrainerConfig()
    
    def initiate_model_trainer(self,train_array,test_array):
        logging.info("Model Trainer Started")
        try:
            logging.info("split train and test data")
            X_train,X_test,Y_train,Y_test = (
                train_array[:,:-1],
                test_array[:,:-1],
                train_array[:,-1],
                test_array[:,-1]
            )
            models = {
                "Random Forest": RandomForestRegressor(),
                "Decision Tree": DecisionTreeRegressor(),
                "Gradient Boosting": GradientBoostingRegressor(),
                "Linear Regression": LinearRegression(),
                "XGBRegressor": XGBRegressor(),
                "CatBoosting Regressor": CatBoostRegressor(verbose=False),
                "AdaBoost Regressor": AdaBoostRegressor(),
            }

            params = {
                "Random Forest": {"n_estimators": [8, 16, 32]},
                "Decision Tree": {},
                "Gradient Boosting": {"learning_rate": [0.1, 0.01], "n_estimators": [50, 100]},
                "Linear Regression": {},
                "XGBRegressor": {"learning_rate": [0.1, 0.01], "n_estimators": [50, 100]},
                "CatBoosting Regressor": {"depth": [6, 8], "learning_rate": [0.05, 0.1], "iterations": [30, 50]},
                "AdaBoost Regressor": {"learning_rate": [0.1, 0.01], "n_estimators": [50, 100]},
            }
            
            model_report:dict = evaluate_models(X_train=X_train,X_test=X_test,y_train=Y_train,y_test=Y_test,models=models,param=params)
            
            logging.info("Model Evaluation Completed")
            bestscore_model = max(sorted(model_report.values()))
            
            
            bestscore_model_name = list(model_report.keys())[
                list(model_report.values()).index(bestscore_model)
            ]
            
            logging.info(f"Best Model is {bestscore_model_name}")
            
            best_model = models[bestscore_model_name]
            
            if(bestscore_model < 0.60):
                raise CustomException("NO BEST MODEL FOUND....")
            save_object(
                file_path=self.model_trainer_config.trained_model_file_path,
                obj=best_model
            )
            logging.info("Model Created and Save and Its Final completed")
            
            predicted=best_model.predict(X_test)
            
            r2_square = r2_score(Y_test, predicted)
            return r2_square
            
        except Exception as e:
            logging.error(str(e))
            raise CustomException(e,sys)