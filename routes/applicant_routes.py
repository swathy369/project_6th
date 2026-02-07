from flask import Blueprint, request, jsonify
from models.application import Application
from database.database import db

application_bp = Blueprint("application", __name__, url_prefix="/applications")


# ✅ Apply for vacancy
@application_bp.route("/apply", methods=["POST"])
def apply_vacancy():
    data = request.get_json()

    applicant_id = data.get("applicant_id")
    vacancy_id = data.get("vacancy_id")

    if not applicant_id or not vacancy_id:
        return jsonify({"error": "Missing data"}), 400

    existing = Application.query.filter_by(
        applicant_id=applicant_id,
        vacancy_id=vacancy_id
    ).first()

    if existing:
        return jsonify({"message": "Already applied"}), 409

    application = Application(
        applicant_id=applicant_id,
        vacancy_id=vacancy_id
    )

    db.session.add(application)
    db.session.commit()

    return jsonify({"message": "Application submitted"}), 201
