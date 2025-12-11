import psycopg2
from psycopg2.extras import RealDictCursor



def get_connection():

    conn = psycopg2.connect(
        dbname="animal_db",
        user="postgres",
        password="postgres",
        host="localhost",
        port="5432"
    )
    return conn


def get_cursor_dict(conn):
    return conn.cursor(cursor_factory=RealDictCursor)
