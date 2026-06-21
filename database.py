import pymysql
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

def get_connection():
    """Helper function to open and return a database connection."""
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )