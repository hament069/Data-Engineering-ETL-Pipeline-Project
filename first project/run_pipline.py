from logger import get_logger
import extract
import transform
import load

logger = get_logger()

def run_pipline():
    try:
        logger.info("pipline started")
        #extract.main()
        transform.main()
        load.main()
        logger.info("Pipline completed succesfully")
    except Exception as e:
        logger.error("pipline failed {e}")
        raise

if __name__ =="__main__":
    run_pipline()