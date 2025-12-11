from db.db import get_connection, get_cursor_dict


class ShelterRepository:
    """
    Репозиторій для роботи з таблицею shelters.
    Містить CRUD-операції:
    - список усіх притулків
    - отримання одного притулку
    - створення
    - оновлення
    - видалення
    """

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute("SELECT * FROM shelters ORDER BY id;")
        shelters = cursor.fetchall()

        conn.close()
        return shelters

    @staticmethod
    def get_by_id(shelter_id):
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute("SELECT * FROM shelters WHERE id = %s;", (shelter_id,))
        shelter = cursor.fetchone()

        conn.close()
        return shelter

    @staticmethod
    def create(name, address, capacity):
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute(
            """
            INSERT INTO shelters (name, address, capacity)
            VALUES (%s, %s, %s)
            RETURNING *;
            """,
            (name, address, capacity)
        )

        new_shelter = cursor.fetchone()
        conn.commit()
        conn.close()

        return new_shelter

    @staticmethod
    def update(shelter_id, name, address, capacity):
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute(
            """
            UPDATE shelters
            SET name = %s,
                address = %s,
                capacity = %s
            WHERE id = %s
            RETURNING *;
            """,
            (name, address, capacity, shelter_id)
        )

        updated_shelter = cursor.fetchone()
        conn.commit()
        conn.close()

        return updated_shelter

    @staticmethod
    def delete(shelter_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM shelters WHERE id = %s;", (shelter_id,))
        conn.commit()
        conn.close()
