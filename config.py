import os
from sqlalchemy import create_engine
import logging

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# API url
url = "https://fakestoreapi.com/products"

# USTAWIENIA BAZY DANYCH (MS SQL Server)
connection_string_template = (
    "mssql+pyodbc://localhost\\SQLEXPRESS/{db_name}?"
    "driver=ODBC+Driver+18+for+SQL+Server&"
    "trusted_connection=yes&"
    "Encrypt=yes&"
    "TrustServerCertificate=yes"
)

# SQL engine Product Categories
engine_db_product_categories = create_engine(
    connection_string_template.format(db_name="product_categories")
)

# SQL engine Sales Performance
engine_db_sales_performance = create_engine(
    connection_string_template.format(db_name="sales_performance")
)

# CSV file path to extract 
input_csv_path = os.path.join(BASE_DIR, 'files_in', 'exchange_rates.csv')

# CSV file path to export 
output_csv_path = os.path.join(BASE_DIR, 'files_out', 'category_sales_2025-12-31.csv')

# Logs file path
log_file_path = os.path.join(BASE_DIR, 'files_out', 'logs.log')

# KONFIGURACJA LOGÓW
logging.basicConfig(
    filename=log_file_path, 
    level=logging.INFO, 
    format='%(levelname)s - %(asctime)s - %(name)s - %(message)s'
)
