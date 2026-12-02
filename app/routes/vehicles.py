from flask import Blueprint, request, redirect, url_for, flash
from flask import render_template
from flask_login import login_required, current_user
from ..services import vehicle_service

bp = Blueprint("vehicles", __name__, url_prefix="/vehicles")


@bp.route("/", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        plate = request.form.get("plate", "").strip().upper()
        make = request.form.get("make", "").strip()
        model = request.form.get("model", "").strip()
        color = request.form.get("color", "").strip()

        if not plate.isalnum() or len(plate) > 8:
            flash("Enter a valid license plate (up to 8 letters or numbers).")
            return redirect(url_for("vehicles.index"))

        vehicle_service.create(
            current_user.id, plate, make, model, color
        )
        flash("Vehicle registered successfully.")
        return redirect(url_for("vehicles.index"))

    vehicles = vehicle_service.for_user(current_user.id)
    return render_template("vehicles.html", vehicles=vehicles)
