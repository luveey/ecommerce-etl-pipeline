import pandas as pd
import requests
import requests.exceptions
import logging
logger = logging.getLogger(__name__)
from config import url

def extract_api(api_url):
    try:
        response = requests.get(api_url)
        if response.status_code != 200:
            logger.error(f'Blad polaczenia z API: status = {response.status_code}')
            raise ConnectionError
        data = response.json()
        df_api = pd.json_normalize(data)
    except requests.exceptions.JSONDecodeError : 
        logger.error('Nie mozna zdekodowac do JSON')
        print('Nie mozna zdekodowac do JSON')
        raise
    logger.info(f"Ekstrakcja danych z {api_url} zakonczona")
    return df_api


if __name__ == "__main__": 
    print(extract_api(url))