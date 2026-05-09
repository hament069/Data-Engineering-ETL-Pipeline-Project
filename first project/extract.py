import os
import json
from datetime import datetime
import requests
from logger import get_logger
from config import API_URL,RAW_DIR

logger = get_logger()
# load data from API

def fetch_api_data():
    logger.info("data fetching started")
    try:
        response = requests.get(API_URL,timeout=10)
        if response.status_code == 200:
           return response.json()
        ## or i can use this
        #response.raise_for_status() # if status is 200 is ok other wise it give error
    except Exception as e:
        logger.error(f"API error :{e}")
        return None
    

# save raw json data

def save_raw_data(raw_data):
    # create file name and path
    timestamp = datetime.now().strftime("%y-%m-%d_%H-%M-%S")
    filename = os.path.join(RAW_DIR,f"crypto_raw_{timestamp}.json")
    logger.info("Data insertion started")
    # insert data inside that json file
    with open(filename,'w') as f:
        json.dump(raw_data,f,indent=4)
    logger.info(f"Raw data saved to {filename}")
        
        
def main():
    logger.info("extraction step started")
    raw_data = fetch_api_data()
   

    if raw_data:
        logger.info("Data saving process stared")
        save_raw_data(raw_data)
        logger.info("data Extraction succesfuly")
    else:
        raise Exception("Exteration failed")
        logger.error("Extraction failed")
    logger.info("EXtraction step completed")


# run only when executed directly

if __name__ == "__main__":
    main()