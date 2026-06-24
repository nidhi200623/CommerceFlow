import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Swapna@1980",
        database="ecommerce_store"
    )