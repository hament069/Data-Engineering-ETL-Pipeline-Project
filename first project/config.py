import os
from dotenv import load_dotenv



BASE_ROOT = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_ROOT,"Data")

PROCESS_DIR = os.path.join(DATA_DIR,"clean_csv_files")
os.makedirs(PROCESS_DIR,exist_ok=True)
RAW_DIR = os.path.join(DATA_DIR,"Raw_files")
os.makedirs(RAW_DIR,exist_ok=True)


LOG_DIR = os.path.join(BASE_ROOT,"logs_file")
os.makedirs(LOG_DIR,exist_ok=True)

# database config

load_dotenv()

DB_CONF = {
"dbname":os.getenv("DB_NAME"),
"user":os.getenv("DB_USER"),
"password":os.getenv("DB_PASSWORD"),
"host":os.getenv("DB_HOST"),
"port":os.getenv("DB_PORT")

}


# i also store api in env but my api is public so i not do that

API_URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"


