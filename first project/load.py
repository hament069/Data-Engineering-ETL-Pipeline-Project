import psycopg2
import pandas as pd
import os
from config import PROCESS_DIR,DB_CONF
from logger import get_logger
logger = get_logger()

# get latest csv file 
def get_latest_file():
    logger.info("searching for latest csv file")
    folder_path = os.listdir(PROCESS_DIR)
    # add all file inside list
    files = []
    for f in folder_path:
        if f.endswith(".csv"):
            files.append(f)
       
    # latest csv file
    if files:
       latest_file = max(files,key=lambda x: os.path.getctime(os.path.join(PROCESS_DIR,x)))
       file_path = os.path.join(PROCESS_DIR,latest_file)
       logger.info("latest file selected succesfuly")
       return file_path
    else:
        logger.error("no json file found")
        raise Exception("no json file found")

def save_to_sql(file_path):
    logger.info("data tranformation started")
    df = pd.read_csv(file_path)

    try:
        conn = psycopg2.connect(**DB_CONF)
        cur = conn.cursor()

        data = list(df.itertuples(index=False, name=None))
        cur.executemany("""
        INSERT INTO crypto_prices_project (name, price, timestamp)
        VALUES (%s, %s, %s)""", data)
        conn.commit()
        logger.info(f"Loaded {len(df)} rows inserted into database")
    except Exception as e:
        logger.error(f"Database load failed {e}")
        raise
    finally:
        cur.close()
        conn.close()
        logger.info("connection closed")

def main():
    file_path = get_latest_file()
    save_to_sql(file_path)
    logger.info("csv to sql convertion completed")

if __name__ == "__main__":
    main()