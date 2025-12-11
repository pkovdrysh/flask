from db.db import get_connection

def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    # SQL (create tables, triggers)
    sql = open("db\init_db.sql", "r", encoding="utf-8").read()
    cursor.execute(sql)

    conn.commit()
    conn.close()
