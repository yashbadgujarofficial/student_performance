

from src.components.data_ingestion import DataIngestion
from src.components.data_transforamtion import DataTransformation
from src.components.model_trainer import ModelTrainer


if __name__ == "__main__":
    obj = DataIngestion()
    train_data,test_data = obj.initiate_data_ingestion()
    data_transfromation = DataTransformation()
    train_array,test_array,_ = data_transfromation.initate_data_transformation(train_data,test_data)
    model_traineer = ModelTrainer()
    print(model_traineer.initiate_model_trainer(train_array,test_array,))