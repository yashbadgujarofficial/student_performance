import sys
import os
import pandas as pd
from src.components.model_trainer import ModelTrainer
from src.exception_handling import CustomException
from src.logger import logging
from dataclasses import dataclass
from sklearn.model_selection import train_test_split
from src.components.data_transforamtion import DataTransformation

@dataclass
class DataIngestionConfig:
    train_data_path:str = os.path.join('artifacts','train.csv')
    raw_data_path:str = os.path.join('artifacts','raw.csv')
    test_data_path:str = os.path.join('artifacts','test.csv')
    
class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()
    
    def initiate_data_ingestion(self):
        logging.info("Enter in Data Integestion")
        try:
            df = pd.read_csv(os.path.join('src','data','student_performance_dataset.csv'))
            logging.info('Read the dataset from the source')
            
            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path),exist_ok=True)
            df.to_csv(self.ingestion_config.raw_data_path,index=False,header=True)
            logging.info("Raw Data Added successfully")
            
            logging.info("Now data Going for the Split")
            train_set,test_set = train_test_split(df,random_state=42,train_size=0.2)
            
            logging.info("Data Split successfully")
            train_set.to_csv(self.ingestion_config.train_data_path,index=False,header=True)
            test_set.to_csv(self.ingestion_config.test_data_path,index=False,header=True)
            
            logging.info("Data complete successfully")
            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path
            )
            
        except Exception as e:
            logging.error(str(e))
            raise CustomException(e,sys)
        
if __name__ == "__main__":
    obj = DataIngestion()
    train_data,test_data = obj.initiate_data_ingestion()
    data_transfromation = DataTransformation()
    train_array,test_array,_ = data_transfromation.initate_data_transformation(train_data,test_data)
    model_traineer = ModelTrainer()
    print(model_traineer.initiate_model_trainer(train_array,test_array,))