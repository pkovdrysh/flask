from flask import Blueprint, render_template, request, redirect, url_for
from services.animal_service import AnimalService
from services.shelter_service import ShelterService

animals_web = Blueprint("animals_web", __name__)


@animals_web.route("/animals")
def list_animals():
    animals = AnimalService.get_all_animals()
    shelters = {s["id"]: s["name"] for s in ShelterService.get_all_shelters()}

    # Додаємо назву притулку в кожен запис
    for a in animals:
        a["shelter_name"] = shelters.get(a["shelter_id"], "Невідомо")

    return render_template("animals/list.html", animals=animals)


@animals_web.route("/animals/<int:animal_id>")
def view_animal(animal_id):
    animal = AnimalService.get_animal_by_id(animal_id)
    if not animal:
        return "Animal not found", 404

    shelter = ShelterService.get_shelter_by_id(animal["shelter_id"])

    return render_template("animals/detail.html", animal=animal, shelter=shelter)


@animals_web.route("/animals/new", methods=["GET", "POST"])
def create_animal():
    shelters = ShelterService.get_all_shelters()
    error = None

    if request.method == "POST":
        name = request.form.get("name")
        breed = request.form.get("breed")
        age = request.form.get("age")
        shelter_id = request.form.get("shelter_id")

        result = AnimalService.create_animal(name, breed, int(age), int(shelter_id))

        if isinstance(result, dict) and "error" in result:
            error = result["error"]
        else:
            return redirect(url_for("animals_web.list_animals"))

    return render_template("animals/new.html", shelters=shelters, error=error)


@animals_web.route("/animals/<int:animal_id>/edit", methods=["GET", "POST"])
def edit_animal(animal_id):
    animal = AnimalService.get_animal_by_id(animal_id)
    if not animal:
        return "Animal not found", 404

    shelters = ShelterService.get_all_shelters()
    error = None

    if request.method == "POST":
        name = request.form.get("name")
        breed = request.form.get("breed")
        age = request.form.get("age")
        shelter_id = request.form.get("shelter_id")

        result = AnimalService.update_animal(
            animal_id, name, breed, int(age), int(shelter_id)
        )

        if isinstance(result, dict) and "error" in result:
            error = result["error"]
        else:
            return redirect(url_for("animals_web.view_animal", animal_id=animal_id))

    return render_template("animals/edit.html", animal=animal, shelters=shelters, error=error)


@animals_web.route("/animals/<int:animal_id>/delete", methods=["POST"])
def delete_animal(animal_id):
    AnimalService.delete_animal(animal_id)
    return redirect(url_for("animals_web.list_animals"))
