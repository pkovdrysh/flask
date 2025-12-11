from flask import Blueprint, render_template, request, redirect, url_for
from services.shelter_service import ShelterService
from repositories.animals_repository import AnimalRepository

shelters_web = Blueprint("shelters_web", __name__)


@shelters_web.route("/shelters")
def list_shelters():
    shelters = ShelterService.get_all_shelters()
    animals = AnimalRepository.get_all()

    shelters_with_occupancy = []
    for s in shelters:
        occupied = sum(1 for a in animals if a["shelter_id"] == s["id"])
        s_copy = dict(s)
        s_copy["occupied"] = occupied
        shelters_with_occupancy.append(s_copy)

    return render_template("shelters/list.html", shelters=shelters_with_occupancy)


@shelters_web.route("/shelters/<int:shelter_id>")
def view_shelter(shelter_id):
    shelter = ShelterService.get_shelter_by_id(shelter_id)
    if not shelter:
        # Можна зробити окрему 404-сторінку
        return "Shelter not found", 404

    animals = AnimalRepository.get_all()
    animals_in_shelter = [a for a in animals if a["shelter_id"] == shelter_id]
    occupied = len(animals_in_shelter)

    shelter_with_occupancy = dict(shelter)
    shelter_with_occupancy["occupied"] = occupied

    return render_template(
        "shelters/detail.html",
        shelter=shelter_with_occupancy,
        animals=animals_in_shelter
    )


@shelters_web.route("/shelters/new", methods=["GET", "POST"])
def create_shelter():
    error = None

    if request.method == "POST":
        name = request.form.get("name")
        address = request.form.get("address")
        capacity_raw = request.form.get("capacity")

        try:
            capacity = int(capacity_raw)
        except (TypeError, ValueError):
            error = "Capacity must be a number"
        else:
            result = ShelterService.create_shelter(name, address, capacity)

            if isinstance(result, dict) and "error" in result:
                error = result["error"]
            else:
                return redirect(url_for("shelters_web.list_shelters"))

    return render_template("shelters/new.html", error=error)


@shelters_web.route("/shelters/<int:shelter_id>/edit", methods=["GET", "POST"])
def edit_shelter(shelter_id):
    shelter = ShelterService.get_shelter_by_id(shelter_id)
    if not shelter:
        return "Shelter not found", 404

    error = None

    if request.method == "POST":
        name = request.form.get("name")
        address = request.form.get("address")
        capacity_raw = request.form.get("capacity")

        try:
            capacity = int(capacity_raw)
        except (TypeError, ValueError):
            error = "Capacity must be a number"
        else:
            result = ShelterService.update_shelter(shelter_id, name, address, capacity)

            if isinstance(result, dict) and "error" in result:
                error = result["error"]
            else:
                return redirect(url_for("shelters_web.view_shelter", shelter_id=shelter_id))

    return render_template("shelters/edit.html", shelter=shelter, error=error)


@shelters_web.route("/shelters/<int:shelter_id>/delete", methods=["POST"])
def delete_shelter(shelter_id):
    ShelterService.delete_shelter(shelter_id)
    return redirect(url_for("shelters_web.list_shelters"))
