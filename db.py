import pyodbc

def get_db_connection():
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=LAPTOP-RPE3PN8K;'
        'DATABASE=website_db;'
        'Trusted_Connection=yes;'
    )
    return conn
