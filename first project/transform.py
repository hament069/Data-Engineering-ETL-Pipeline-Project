import os
from logger import get_logger
from config import PROCESS_DIR,RAW_DIR
import pandas as pd
import json
from datetime import datetime

logger = get_logger()

#folder path config

raw_folder = RAW_DIR
processed_folder = PROCESS_DIR


# get latest jscon file

def get_latest_file_path():
   
    logger.info("Searching for latest json file")
    files_path = os.listdir(raw_folder)

    # option one to find all json files
    # files = []
    # for f in files_path:
    #     if f.endswith(".json"):
    #         files.append(f)
    # option two to find all json files
    files = [f for f in files_path if f.endswith(".json")]
    # select max or recent file
    if files:
        latest_File = max(files,key=lambda x: os.path.getctime(os.path.join(raw_folder,x)))
        file_path = os.path.join(raw_folder,latest_File)
        logger.info(f"latest file selected :{file_path}")
        return file_path
    else:
        logger.error("no json files found in raw folder")
        raise Exception("no json file found in raw folder")
    

# clean json data into clean dataframe

def transform_data(file_path):
    logger.info(f"convertion started")
    # json data load data
    with open(file_path,'r') as f:
        data = json.load(f)
        
    
    records = []

    for crypto, value in data.items():
        record = {
            "name": crypto,
            "price": value["usd"],
            "time":datetime.now()
        }
        records.append(record)
    
    df = pd.DataFrame(records)
    logger.info("json to dataframe convertion succesfuly")
    return df


# save dataframe to csv

def df_to_csv(df):
    # create file path
    filename = os.path.join(processed_folder,f"crypto_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv")
    logger.info("convertion started")
    if df is None or df.empty:
        logger.error("Data frame have no data")
        return
    else:
        df.to_csv(filename,index=False)
        logger.info(f"CSV succesfuly created at {filename}")



def main():
    file_path= get_latest_file_path()
    df = transform_data(file_path)
    df_to_csv(df)
    logger.info("transform convertion completed")


if __name__ == "__main__":
    main()


    
# Data\Raw_files\crypto_raw_26-05-06_09-42-28.json