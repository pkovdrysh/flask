from db.db  import get_connection, get_cursor_dict


class AnimalRepository:
    """
    Репозиторій для роботи з таблицею animals.
    Містить всі CRUD-операції:
    - список
    - отримання одного запису
    - створення
    - оновлення
    - видалення
    """

    @staticmethod
    def get_all():
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute("SELECT * FROM animals ORDER BY id;")
        animals = cursor.fetchall()

        conn.close()
        return animals

    @staticmethod
    def get_by_id(animal_id):
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute("SELECT * FROM animals WHERE id = %s;", (animal_id,))
        animal = cursor.fetchone()

        conn.close()
        return animal

    @staticmethod
    def create(name, breed, age, shelter_id):
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute(
            """
            INSERT INTO animals (name, breed, age, shelter_id)
            VALUES (%s, %s, %s, %s)
            RETURNING *;
            """,
            (name, breed, age, shelter_id)
        )

        new_animal = cursor.fetchone()
        conn.commit()
        conn.close()

        return new_animal

    @staticmethod
    def update(animal_id, name, breed, age, shelter_id):
        conn = get_connection()
        cursor = get_cursor_dict(conn)

        cursor.execute(
            """
            UPDATE animals
            SET name = %s,
                breed = %s,
                age = %s,
                shelter_id = %s
            WHERE id = %s
            RETURNING *;
            """,
            (name, breed, age, shelter_id, animal_id)
        )

        updated_animal = cursor.fetchone()
        conn.commit()
        conn.close()

        return updated_animal

    @staticmethod
    def delete(animal_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM animals WHERE id = %s;", (animal_id,))
        conn.commit()
        conn.close()
