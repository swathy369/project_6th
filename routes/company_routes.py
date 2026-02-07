from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from models.vacancy import Vacancy
from models.company import Company
from decorators import company_required
from database.database import db

company_bp = Blueprint('company', __name__, url_prefix='/company')

@company_bp.route('/dashboard')
@login_required
@company_required
def dashboard():
    company = Company.query.filter_by(user_id=current_user.id).first()
    if company:
        vacancies = Vacancy.query.filter_by(company_id=company.id).all()
    else:
        vacancies = []
    return render_template('company/dashboard.html', vacancies=vacancies)

@company_bp.route('/search')
@login_required
@company_required
def search():
    query = request.args.get('query', '')
    if not query:
        return redirect(url_for('company.dashboard'))
    
    company = Company.query.filter_by(user_id=current_user.id).first()
    if company:
        vacancies = Vacancy.query.filter(
            Vacancy.company_id == company.id,
            Vacancy.title.ilike(f'%{query}%')
        ).all()
    else:
        vacancies = []
    
    return render_template('company/search_results.html', vacancies=vacancies, query=query)
