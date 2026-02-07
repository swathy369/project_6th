#!/usr/bin/env python
"""
route_inspector.py - Day 5 Route Inspection Tool
Shows all registered routes, blueprints, and endpoints
Useful for debugging route issues
"""

from app import app
from database.database import db
from models.vacancy import Vacancy
from models.company import Company
from models.applicant import Applicant
from models.user import User

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def inspect_blueprints():
    """Show all registered blueprints"""
    print_section("1. REGISTERED BLUEPRINTS")
    
    if not app.blueprints:
        print("  [ERROR] No blueprints registered!")
        return False
    
    print("\n  Blueprint Name    | URL Prefix     | Status")
    print("  " + "-" * 66)
    
    count = 0
    for blueprint_name, blueprint_obj in sorted(app.blueprints.items()):
        prefix = blueprint_obj.url_prefix or "(none)"
        print(f"  {blueprint_name:17} | {prefix:14} | OK")
        count += 1
    
    print(f"\n  Total: {count} blueprints registered")
    return True

def inspect_routes():
    """Show all registered routes"""
    print_section("2. ALL REGISTERED ROUTES")
    
    routes_by_blueprint = {}
    
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static':
            # Extract blueprint name from endpoint
            blueprint = rule.endpoint.split('.')[0] if '.' in rule.endpoint else 'main'
            
            if blueprint not in routes_by_blueprint:
                routes_by_blueprint[blueprint] = []
            
            # Get methods
            methods = [m for m in rule.methods if m not in ['HEAD', 'OPTIONS']]
            method_str = ', '.join(sorted(methods))
            
            routes_by_blueprint[blueprint].append({
                'methods': method_str,
                'rule': rule.rule,
                'endpoint': rule.endpoint
            })
    
    total_routes = 0
    for blueprint_name in sorted(routes_by_blueprint.keys()):
        routes = routes_by_blueprint[blueprint_name]
        print(f"\n  {blueprint_name.upper()} ({len(routes)} routes):")
        print("  " + "-" * 66)
        
        for route in sorted(routes, key=lambda x: x['rule']):
            method = route['methods'].ljust(10)
            rule = route['rule'].ljust(30)
            endpoint = route['endpoint']
            print(f"    {method} | {rule} | {endpoint}")
            total_routes += 1
    
    print(f"\n  Total: {total_routes} routes registered")
    return total_routes > 0

def check_database():
    """Check database status and data"""
    print_section("3. DATABASE STATUS")
    
    try:
        with app.app_context():
            # Check users
            user_count = User.query.count()
            print(f"\n  Users: {user_count}")
            if user_count > 0:
                for user in User.query.limit(3).all():
                    print(f"    - {user.email} (Role: {user.role})")
            
            # Check companies
            company_count = Company.query.count()
            print(f"\n  Companies: {company_count}")
            if company_count > 0:
                for company in Company.query.limit(3).all():
                    print(f"    - {company.company_name} (ID: {company.id})")
            
            # Check applicants
            applicant_count = Applicant.query.count()
            print(f"\n  Applicants: {applicant_count}")
            if applicant_count > 0:
                for applicant in Applicant.query.limit(3).all():
                    user = User.query.get(applicant.user_id)
                    print(f"    - {user.name if user else 'Unknown'} (ID: {applicant.id})")
            
            # Check vacancies
            vacancy_count = Vacancy.query.count()
            print(f"\n  Vacancies: {vacancy_count}")
            if vacancy_count > 0:
                for vacancy in Vacancy.query.limit(5).all():
                    print(f"    - {vacancy.title} (ID: {vacancy.id}, Company: {vacancy.company_id})")
            
            return True
    except Exception as e:
        print(f"\n  [ERROR] Database connection failed: {e}")
        return False

def check_app_config():
    """Check Flask app configuration"""
    print_section("4. FLASK APP CONFIGURATION")
    
    print(f"\n  Debug Mode: {app.debug}")
    print(f"  Testing: {app.testing}")
    print(f"  App Name: {app.name}")
    print(f"  Root Path: {app.root_path}")
    print(f"  Instance Path: {app.instance_path}")
    
    # Check important config values
    print(f"\n  SQLALCHEMY_DATABASE_URI: {app.config.get('SQLALCHEMY_DATABASE_URI', 'Not set')}")
    print(f"  SECRET_KEY: {'*' * 20 if app.config.get('SECRET_KEY') else 'Not set'}")
    
    return True

def check_login_manager():
    """Check Flask-Login configuration"""
    print_section("5. AUTHENTICATION SYSTEM")
    
    from flask_login import LoginManager
    
    # Check if login_manager is initialized
    if app.extensions.get('login'):
        login_manager = app.extensions['login']
        print(f"\n  Flask-Login: Initialized")
        print(f"  Login View: {login_manager.login_view}")
    else:
        print(f"\n  Flask-Login: Not initialized")
    
    return True

def run_quick_tests():
    """Run quick tests of key functionality"""
    print_section("6. QUICK FUNCTIONALITY TESTS")
    
    with app.app_context():
        tests_passed = 0
        tests_total = 5
        
        # Test 1: GET /vacancies exists
        try:
            test1 = False
            for rule in app.url_map.iter_rules():
                if rule.rule == '/vacancies' and 'GET' in rule.methods:
                    test1 = True
                    break
            print(f"\n  Test 1: GET /vacancies route exists")
            print(f"    Result: {'PASS' if test1 else 'FAIL'}")
            if test1:
                tests_passed += 1
        except Exception as e:
            print(f"    Result: FAIL ({e})")
        
        # Test 2: POST /applications/apply exists
        try:
            test2 = False
            for rule in app.url_map.iter_rules():
                if rule.rule == '/applications/apply' and 'POST' in rule.methods:
                    test2 = True
                    break
            print(f"\n  Test 2: POST /applications/apply route exists")
            print(f"    Result: {'PASS' if test2 else 'FAIL'}")
            if test2:
                tests_passed += 1
        except Exception as e:
            print(f"    Result: FAIL ({e})")
        
        # Test 3: Database has vacancies
        try:
            vacancy_count = Vacancy.query.count()
            test3 = vacancy_count > 0
            print(f"\n  Test 3: Database has vacancies")
            print(f"    Result: {'PASS' if test3 else 'FAIL'} ({vacancy_count} vacancies found)")
            if test3:
                tests_passed += 1
        except Exception as e:
            print(f"    Result: FAIL ({e})")
        
        # Test 4: All blueprints registered
        try:
            test4 = len(app.blueprints) == 4
            expected = {'auth', 'application', 'company', 'vacancy'}
            actual = set(app.blueprints.keys())
            print(f"\n  Test 4: All 4 blueprints registered")
            print(f"    Expected: {expected}")
            print(f"    Actual: {actual}")
            print(f"    Result: {'PASS' if test4 else 'FAIL'}")
            if test4:
                tests_passed += 1
        except Exception as e:
            print(f"    Result: FAIL ({e})")
        
        # Test 5: Login manager configured
        try:
            test5 = 'login' in app.extensions
            print(f"\n  Test 5: Flask-Login is configured")
            print(f"    Result: {'PASS' if test5 else 'FAIL'}")
            if test5:
                tests_passed += 1
        except Exception as e:
            print(f"    Result: FAIL ({e})")
        
        print(f"\n  Tests Passed: {tests_passed}/{tests_total}")
        return tests_passed == tests_total

def print_summary():
    """Print final summary"""
    print_section("SUMMARY")
    print("""
  This inspection shows:
  1. All registered blueprints and their URL prefixes
  2. All available routes with HTTP methods
  3. Database status and sample data
  4. Flask configuration
  5. Authentication system status
  6. Quick functionality tests
  
  Next Steps:
  1. Start Flask server: python app.py
  2. Test endpoints with Thunder Client
  3. Verify database has sample data
  4. Check authentication works
  
  For more details, see:
  - DAY_5_API_TESTING_GUIDE.md
  - THUNDER_CLIENT_TESTING_GUIDE.md
  - DAY_5_COMPLETION_GUIDE.md
  """)
    print("=" * 70)

def main():
    """Main function"""
    print("\n")
    print("=" * 70)
    print("  DAY 5 - ROUTE & PROJECT INSPECTION TOOL".center(70))
    print("=" * 70)
    
    # Run all checks
    inspect_blueprints()
    inspect_routes()
    check_database()
    check_app_config()
    check_login_manager()
    run_quick_tests()
    print_summary()

if __name__ == '__main__':
    main()
