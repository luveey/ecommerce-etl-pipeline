from config import output_csv_path
import logging, sys
logger = logging.getLogger(__name__)

def load(df_to_db, df_to_csv, engine):
    try:
        with engine.connect() as conn:
            df_to_db.to_sql(name='sales_performance', con=conn, if_exists='replace', index=False)
            logger.info('Zaladowano pliki do bazy danych')
        df_to_csv.to_csv(output_csv_path, index=False)
        logger.info('Zaladowano pliki do csv')
    except Exception as e:
        logger.error(f'Blad : {e}')
        sys.exit(1)
    
       
        
        




