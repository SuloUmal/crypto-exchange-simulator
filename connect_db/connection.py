import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="crypto_db",
        user="your_user",
        password="your_password",
        host="127.0.0.1",
        port=5432
    )