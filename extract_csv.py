import pandas as pd
from config import input_csv_path
import logging

logger = logging.getLogger(__name__)

def extract_csv(csv_path):
    try:
        df_csv = pd.read_csv(csv_path)
    except FileNotFoundError:
        logger.error("Nie znaleziono pliku")
        raise
    except Exception as e :
        logger.error(f'Blad: {e}')
        raise

    logger.info(f"Ekstrakcja danych z {csv_path} zakonczona")
    return(df_csv)

if __name__ == "__main__": 
    df = extract_csv(input_csv_path)
    print(df.head())


