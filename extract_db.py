import pandas as pd
from config import engine_db_product_categories
import logging
from sqlalchemy.exc import InterfaceError, ProgrammingError
logger = logging.getLogger(__name__)


def extract_db(engine_e):
    try:
        with engine_e.connect() as conn:
            df_db = pd.read_sql('SELECT * FROM categories', engine_e)    
    except InterfaceError:
        logger.error(f"Nie mozna nawiazac polaczenia z baza danych")
        raise    
    except ProgrammingError:
        logger.error("Nie znaleziono tabeli")
        raise

    
    if df_db is None :
        logger.info('Pusty dataframe')
        raise('Pusty dataframe z "SELECT * FROM categories"')
    logger.info(f"Ekstrakcja danych z {engine_e} zakonczona")   
    return (df_db)

if __name__ == "__main__": 
    print(extract_db(engine_db_product_categories))