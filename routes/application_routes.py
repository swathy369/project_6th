from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from database.database import db
from models.application import Application

application_bp = Blueprint('application', __name__, url_prefix='/applications')

@application_bp.route('/apply', methods=['POST'])
def apply_for_vacancy():
    """Submit an application for a vacancy"""
    data = request.get_json()
    
    if not data or not data.get('vacancy_id'):
        return jsonify({'error': 'vacancy_id is required'}), 400
    
    try:
        application = Application(
            applicant_id=data.get('applicant_id'),
            vacancy_id=data.get('vacancy_id'),
            status='Pending'
        )
        db.session.add(application)
        db.session.commit()
        return jsonify({
            'message': 'Application submitted successfully',
            'application_id': application.id
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@application_bp.route('/', methods=['GET'])
@login_required
def list_applications():
    """List all applications for the current user"""
    applications = Application.query.filter_by(user_id=current_user.id).all()
    return render_template('applicant/applications.html', applications=applications)

@application_bp.route('/<int:application_id>', methods=['GET'])
@login_required
def view_application(application_id):
    """View a specific application"""
    application = Application.query.get_or_404(application_id)
    
    # Check if user owns this application
    if application.user_id != current_user.id:
        flash('You do not have permission to view this application', 'danger')
        return redirect(url_for('application.list_applications'))
    
    return render_template('applicant/application_detail.html', application=application)

@application_bp.route('/<int:application_id>/delete', methods=['POST'])
@login_required
def delete_application(application_id):
    """Delete an application"""
    application = Application.query.get_or_404(application_id)
    
    # Check if user owns this application
    if application.user_id != current_user.id:
        flash('You do not have permission to delete this application', 'danger')
        return redirect(url_for('application.list_applications'))
    
    db.session.delete(application)
    db.session.commit()
    flash('Application deleted successfully', 'success')
    return redirect(url_for('application.list_applications'))
