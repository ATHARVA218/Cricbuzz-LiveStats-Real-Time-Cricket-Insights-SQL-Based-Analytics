import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Atharva#1818",
        database="cricbuzz_db"
    )



conn = get_connection()
print("Connected successfully")