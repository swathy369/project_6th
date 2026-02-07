#!/usr/bin/env python
"""
Check if Flask app can access database tables during runtime
"""
from app import create_app
from database.database import db

app = create_app()

with app.app_context():
    print(f"Flask Config Database URI: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print(f"\nAttempting to query tables from Flask app context:\n")
    
    try:
        # Try to query each model
        from models.user import User
        from models.applicant import Applicant
        from models.company import Company
        from models.vacancy import Vacancy
        from models.application import Application
        
        models = [
            ("User", User),
            ("Applicant", Applicant),
            ("Company", Company),
            ("Vacancy", Vacancy),
            ("Application", Application),
        ]
        
        for model_name, model in models:
            count = model.query.count()
            print(f"✅ {model_name}: {count} records")
            
    except Exception as e:
        print(f"❌ Error querying models: {e}")
        print(f"   This means the table exists in the file but Flask can't access it")
