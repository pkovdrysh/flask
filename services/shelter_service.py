from repositories.shelters_repository import ShelterRepository
from repositories.animals_repository import AnimalRepository


class ShelterService:
    """
    Сервісний шар для роботи з притулками.
    Містить бізнес-логіку:
    - управління притулками
    - перевірка залежних даних (тваринок)
    - валідація введених даних
    """

    @staticmethod
    def get_all_shelters():
        """
        Повертає список усіх притулків.
        """
        return ShelterRepository.get_all()

    @staticmethod
    def get_shelter_by_id(shelter_id):
        """
        Повертає один притулок по ID.
        """
        return ShelterRepository.get_by_id(shelter_id)

    @staticmethod
    def create_shelter(name, address, capacity):
        """
        Створює новий притулок.
        Можна додати валідацію:
        - capacity > 0
        """

        if capacity <= 0:
            return {"error": "Capacity must be greater than 0"}

        return ShelterRepository.create(name, address, capacity)

    @staticmethod
    def update_shelter(shelter_id, name, address, capacity):
        """
        Оновлює дані притулку.
        """

        shelter = ShelterRepository.get_by_id(shelter_id)
        if not shelter:
            return {"error": "Shelter not found"}

        if capacity <= 0:
            return {"error": "Capacity must be greater than 0"}

        return ShelterRepository.update(shelter_id, name, address, capacity)

    @staticmethod
    def delete_shelter(shelter_id):
        """
        Видаляє притулок.
        Важливо: потрібно перевірити, чи в притулку ще є тваринки.
        Якщо є → повернути помилку.
        """

        shelter = ShelterRepository.get_by_id(shelter_id)
        if not shelter:
            return {"error": "Shelter not found"}

        # Перевірка: чи є тваринки в цьому притулку
        animals = AnimalRepository.get_all()
        animals_in_shelter = [a for a in animals if a["shelter_id"] == shelter_id]

        if animals_in_shelter:
            return {"error": "Cannot delete shelter: it still has animals"}

        return ShelterRepository.delete(shelter_id)
