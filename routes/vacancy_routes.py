from flask import Blueprint, request, jsonify
from database.database import db
from models.vacancy import Vacancy
from flask_login import login_required, current_user

vacancy_bp = Blueprint('vacancy', __name__, url_prefix='/vacancies')


@vacancy_bp.route('/add', methods=['POST'])
@login_required
def add_vacancy():
    data = request.json

    vacancy = Vacancy(
        title=data['title'],
        description=data['description'],
        location=data['location'],
        salary=data.get('salary'),
        vacancy_type=data.get('vacancy_type'),
        company_id=data['company_id']
    )

    db.session.add(vacancy)
    db.session.commit()

    return jsonify({"message": "Vacancy created successfully"}), 201


@vacancy_bp.route("/", methods=["GET"])
@vacancy_bp.route("", methods=["GET"])
def list_vacancies():
    vacancies = Vacancy.query.all()

    results = []
    for v in vacancies:
        results.append({
            "id": v.id,
            "title": v.title,
            "description": v.description,
            "location": v.location,
            "salary": v.salary,
            "vacancy_type": v.vacancy_type,
            "company_id": v.company_id,
            "created_at": v.created_at
        })

    return jsonify(results), 200


@vacancy_bp.route('/update/<int:id>', methods=['PUT'])
@login_required
def update_vacancy(id):
    vacancy = Vacancy.query.get_or_404(id)
    data = request.json

    vacancy.title = data.get('title', vacancy.title)
    vacancy.description = data.get('description', vacancy.description)
    vacancy.location = data.get('location', vacancy.location)
    vacancy.salary = data.get('salary', vacancy.salary)
    vacancy.vacancy_type = data.get('vacancy_type', vacancy.vacancy_type)

    db.session.commit()
    return jsonify({"message": "Vacancy updated successfully"})


# Also accept RESTful PUT on /vacancies/<id>
@vacancy_bp.route('/<int:id>', methods=['PUT'])
@login_required
def update_vacancy_rest(id):
    return update_vacancy(id)


@vacancy_bp.route('/delete/<int:id>', methods=['DELETE'])
@login_required
def delete_vacancy(id):
    vacancy = Vacancy.query.get_or_404(id)
    db.session.delete(vacancy)
    db.session.commit()

    return jsonify({"message": "Vacancy deleted successfully"})


# Also accept RESTful DELETE on /vacancies/<id>
@vacancy_bp.route('/<int:id>', methods=['DELETE'])
@login_required
def delete_vacancy_rest(id):
    return delete_vacancy(id)


@vacancy_bp.route("/create", methods=["POST"])
@login_required
def create_vacancy():
    data = request.get_json()

    title = data.get("title")
    description = data.get("description")
    location = data.get("location")
    salary = data.get("salary")
    vacancy_type = data.get("vacancy_type")

    if not title or not description:
        return jsonify({"error": "Title and description are required"}), 400

    vacancy = Vacancy(
        title=title,
        description=description,
        location=location,
        salary=salary,
        vacancy_type=vacancy_type,
        company_id=current_user.id
    )

    db.session.add(vacancy)
    db.session.commit()

    return jsonify({"message": "Vacancy created successfully"}), 201


@vacancy_bp.route('/<int:id>', methods=['GET'])
def get_vacancy(id):
    vacancy = Vacancy.query.get_or_404(id)
    result = {
        "id": vacancy.id,
        "title": vacancy.title,
        "description": vacancy.description,
        "location": vacancy.location,
        "salary": vacancy.salary,
        "vacancy_type": vacancy.vacancy_type,
        "company_id": vacancy.company_id,
        "created_at": vacancy.created_at
    }
    return jsonify(result), 200
