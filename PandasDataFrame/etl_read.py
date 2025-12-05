import pandas as pd
import psycopg2
from sqlalchemy import create_engine
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

db_connection = 'posgresql+psycopg2://dataeng_fauzan:EAY5i8QVYf32vkh@db-bigdata-prod-m.ckqjsyicx77h.ap-southeast-1.rds.amazonaws.com:5432/data_mart'
engine = create_engine(db_connection)

def extract_data(stock_daily):
    try:
        table_name = "stock_daily"
        df = pd.read_sql("stock_daily", conn=engine)
        logger.info('Data extracted is succesful')
        return df
    except Exception as e:
        logger.error(f'Error extracting data: {e}')
        raise

def load_data(df, PandasDataFrame):
    try:
        df.to_csv(PandasDataFrame, index=False)
        logger.info('Data loading is succesful.')
    except Exception as e:
        logger.error(f'Error loading data: {e}')
        raise
