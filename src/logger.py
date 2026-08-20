import logging
import os
from datetime import datetime

LOG_FILE_NAME = f"{datetime.now().strftime('%d_%m_%Y-%H_%M_%S')}.log"
LOG_PATH = os.path.join(os.getcwd(),"logs",LOG_FILE_NAME)
os.makedirs(LOG_PATH)

LOG_FILE_PATH = os.path.join(LOG_PATH,LOG_FILE_NAME)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[%(asctime)s] : %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
