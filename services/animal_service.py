from repositories.animals_repository import AnimalRepository
from repositories.shelters_repository import ShelterRepository


class AnimalService:
    """
    Сервісний шар для роботи з тваринами.
    Завдання:
    - інкапсулювати бізнес-логіку
    - спростити контролери (Flask маршрути)
    - додати додаткові перевірки та високорівневі операції
    """

    @staticmethod
    def get_all_animals():
        """
        Повертає список усіх тваринок.
        """
        return AnimalRepository.get_all()

    @staticmethod
    def get_animal_by_id(animal_id):
        """
        Повертає одну тваринку за ID.
        """
        return AnimalRepository.get_by_id(animal_id)

    @staticmethod
    def create_animal(name, breed, age, shelter_id):
        """
        Створює нову тваринку.
        Перед створенням можна додати бізнес-логіку:
        - чи існує притулок?
        - чи є місце (capacity)?
        """

        # Перевірка: чи існує shelter_id
        shelter = ShelterRepository.get_by_id(shelter_id)
        if not shelter:
            return {"error": "Shelter not found"}

        # Перевірка capacity
        # (Спрощена логіка у сервісі — детальна реалізована у stored procedure)

        animals = AnimalRepository.get_all()
        count = sum(1 for a in animals if a["shelter_id"] == shelter_id)

        if count >= shelter["capacity"]:
            return {"error": "Shelter capacity exceeded"}

        # Створюємо тваринку
        return AnimalRepository.create(name, breed, age, shelter_id)

    @staticmethod
    def update_animal(animal_id, name, breed, age, shelter_id):
        """
        Оновлює дані тваринки.
        Також перевіряємо існування притулку.
        """

        shelter = ShelterRepository.get_by_id(shelter_id)
        if not shelter:
            return {"error": "Shelter not found"}

        return AnimalRepository.update(animal_id, name, breed, age, shelter_id)

    @staticmethod
    def delete_animal(animal_id):
        """
        Видаляє тваринку.
        """
        return AnimalRepository.delete(animal_id)
