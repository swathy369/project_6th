#!/usr/bin/env python
"""
DAY 5 - Sample Data Setup Script
This script populates the database with sample data for testing APIs
"""

from app import app
from database.database import db
from models.user import User
from models.company import Company
from models.applicant import Applicant
from models.vacancy import Vacancy
from models.application import Application

def create_sample_data():
    """Create sample data for testing"""
    
    with app.app_context():
        # Clear existing data (optional - comment out if you want to keep existing data)
        # db.drop_all()
        # db.create_all()
        
        print("=" * 60)
        print("Setting up sample data for Day 5 testing...")
        print("=" * 60)
        
        # Create Users
        print("\n[1] Creating users...")
        
        company_user = User.query.filter_by(email='company@example.com').first()
        if not company_user:
            company_user = User(
                name='Company Admin',
                email='company@example.com',
                role='company'
            )
            company_user.set_password('password123')
            db.session.add(company_user)
            db.session.commit()
            print("    -> Company user created: company@example.com")
        else:
            print("    -> Company user already exists")
        
        applicant_user = User.query.filter_by(email='applicant@example.com').first()
        if not applicant_user:
            applicant_user = User(
                name='John Doe',
                email='applicant@example.com',
                role='applicant'
            )
            applicant_user.set_password('password123')
            db.session.add(applicant_user)
            db.session.commit()
            print("    -> Applicant user created: applicant@example.com")
        else:
            print("    -> Applicant user already exists")
        
        # Create Company Profile
        print("\n[2] Creating company profile...")
        company = Company.query.filter_by(user_id=company_user.id).first()
        if not company:
            company = Company(
                user_id=company_user.id,
                company_name='Tech Solutions Inc.',
                industry='Technology',
                description='Leading tech company',
                location='San Francisco, CA'
            )
            db.session.add(company)
            db.session.commit()
            print(f"    -> Company created: {company.company_name} (ID: {company.id})")
        else:
            print("    -> Company profile already exists")
        
        # Create Applicant Profile
        print("\n[3] Creating applicant profile...")
        applicant = Applicant.query.filter_by(user_id=applicant_user.id).first()
        if not applicant:
            applicant = Applicant(
                user_id=applicant_user.id
            )
            db.session.add(applicant)
            db.session.commit()
            print(f"    -> Applicant created: {applicant_user.name} (ID: {applicant.id})")
        else:
            print("    -> Applicant profile already exists")
        
        # Create Vacancies
        print("\n[4] Creating vacancies...")
        
        vacancies_data = [
            {
                'title': 'Senior Python Developer',
                'description': '5+ years Python experience, Flask/Django expertise',
                'location': 'San Francisco, CA',
                'salary': 120000,
                'vacancy_type': 'Full-time'
            },
            {
                'title': 'Junior React Developer',
                'description': 'Entry-level React position, strong JavaScript skills',
                'location': 'New York, NY',
                'salary': 75000,
                'vacancy_type': 'Full-time'
            },
            {
                'title': 'Full Stack Developer',
                'description': 'MERN stack, 3+ years experience',
                'location': 'Remote',
                'salary': 95000,
                'vacancy_type': 'Full-time'
            }
        ]
        
        for vac_data in vacancies_data:
            existing = Vacancy.query.filter_by(
                title=vac_data['title'],
                company_id=company.id
            ).first()
            
            if not existing:
                vacancy = Vacancy(
                    title=vac_data['title'],
                    description=vac_data['description'],
                    location=vac_data['location'],
                    salary=vac_data['salary'],
                    vacancy_type=vac_data['vacancy_type'],
                    company_id=company.id
                )
                db.session.add(vacancy)
                db.session.commit()
                print(f"    -> Vacancy created: {vacancy.title} (ID: {vacancy.id})")
            else:
                print(f"    -> Vacancy already exists: {vac_data['title']}")
        
        # Create Applications
        print("\n[5] Creating applications...")
        
        vacancy = Vacancy.query.first()
        existing_app = Application.query.filter_by(
            applicant_id=applicant.id,
            vacancy_id=vacancy.id
        ).first()
        
        if not existing_app:
            application = Application(
                applicant_id=applicant.id,
                vacancy_id=vacancy.id,
                status='Pending'
            )
            db.session.add(application)
            db.session.commit()
            print(f"    -> Application created (ID: {application.id})")
        else:
            print("    -> Application already exists")
        
        # Display summary
        print("\n" + "=" * 60)
        print("SAMPLE DATA SETUP COMPLETE!")
        print("=" * 60)
        
        print("\n[SUMMARY]")
        print(f"  Total Users: {User.query.count()}")
        print(f"  Total Companies: {Company.query.count()}")
        print(f"  Total Applicants: {Applicant.query.count()}")
        print(f"  Total Vacancies: {Vacancy.query.count()}")
        print(f"  Total Applications: {Application.query.count()}")
        
        print("\n[TEST CREDENTIALS]")
        print("  Company Account:")
        print("    Email: company@example.com")
        print("    Password: password123")
        print("\n  Applicant Account:")
        print("    Email: applicant@example.com")
        print("    Password: password123")
        
        print("\n[TEST DATA READY]")
        print("  Use these IDs in your API tests:")
        print(f"    Company ID: {company.id}")
        print(f"    Applicant ID: {applicant.id}")
        vacancy = Vacancy.query.first()
        if vacancy:
            print(f"    Vacancy ID: {vacancy.id}")
        
        print("\n" + "=" * 60)

if __name__ == '__main__':
    create_sample_data()
