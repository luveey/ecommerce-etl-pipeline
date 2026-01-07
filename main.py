from extract_csv import extract_csv
from extract_api import extract_api
from extract_db import extract_db
from load_proj2 import load
from transform_cleaning_proj2 import transform
from sqlalchemy.exc import SAWarning
from config import url, input_csv_path, engine_db_product_categories, engine_db_sales_performance
import logging, sys, warnings

logger = logging.getLogger(__name__)

logger.info("Rozpoczeto proces ETL")
try :
    df_csv = extract_csv(input_csv_path)
except Exception:
    sys.exit(1)
try:
    df_api = extract_api(url)
except Exception as e:
    sys.exit(1)
try:
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", category=SAWarning)
        df_dp = extract_db(engine_db_product_categories)
except Exception:
    sys.exit(1)

dfs_list = transform(df_csv, df_api,df_dp)

db_df = dfs_list[0]

csv_df = dfs_list[1]
with warnings.catch_warnings():
    warnings.filterwarnings("ignore",category=SAWarning)
    load(db_df,csv_df,engine_db_sales_performance)

logger.info("Zakonczono proces ETL")

