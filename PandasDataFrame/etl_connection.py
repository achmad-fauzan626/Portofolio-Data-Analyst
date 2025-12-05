import psycopg2

hostname = 'db-bigdata-prod-m.ckqjsyicx77h.ap-southeast-1.rds.amazonaws.com'
database = 'data_mart'
username = 'dataeng_fauzan'
pwd = 'EAY5i8QVYf32vkh'
port_id = 5432
conn = None
cur = None

try:
    conn = psycopg2.connect(
        host = hostname,
        dbname = database,
        user = username,
        password = pwd,
        port = port_id)
    
    cur = conn.cursor()

except Exception as error:
    print(error)