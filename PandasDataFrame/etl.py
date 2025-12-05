import pandas as pd
from sqlalchemy import  create_engine

# Ekstract Task
uld = 'etl'
pwd = 'EAY5i8QVYf32vkh'
server = 'db-bigdata-prod-m.ckqjsyicx77h.ap-southeast-1.rds.amazonaws.com'
database = 'data_mart'

engine = create_engine(f'postgresql://{uld}:{pwd}@{server}:5432/{database}')
sql = "SELECT * FROM wms.stock_daily;"

df = pd.read_
df.head()
