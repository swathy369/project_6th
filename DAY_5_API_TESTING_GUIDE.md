# ✅ Day 5: Flask API Testing & Verification Guide

## 📋 Project Overview
Your Flask application uses **Blueprints** to organize routes into modules. Each Blueprint has a `url_prefix` that gets added to all its routes.

---

## 🎯 Step 1: Understand Your Blueprint Structure

### Blueprint Registration (in `app.py`)
```
✅ auth_bp         → url_prefix = '/auth'
✅ application_bp  → url_prefix = '/applications'
✅ company_bp      → url_prefix = '/company'
✅ vacancy_bp      → url_prefix = '/vacancies'
```

### How URLs are Built
**Final URL = Base URL + Blueprint Prefix + Route Path**

Example:
```
Base: http://localhost:5000
Blueprint: application_bp with prefix='/applications'
Route: @application_bp.route('/apply', methods=['POST'])
Final URL: http://localhost:5000/applications/apply
```

---

## 🚀 Step 2: Complete API Endpoint List

### 🔐 Authentication Routes (`/auth`)
| Method | Endpoint | Purpose | Login Required |
|--------|----------|---------|-----------------|
| GET/POST | `/auth/login` | User login | ❌ No |
| GET | `/auth/logout` | User logout | ✅ Yes |

---

### 📝 Application Routes (`/applications`)
| Method | Endpoint | Purpose | Login Required | Notes |
|--------|----------|---------|-----------------|-------|
| POST | `/applications/apply` | Submit job application | ❌ No | Needs: `applicant_id`, `vacancy_id` |
| GET | `/applications/` | List all applications | ✅ Yes | Returns HTML page |
| GET | `/applications/<id>` | View specific application | ✅ Yes | Returns HTML page |
| POST | `/applications/<id>/delete` | Delete application | ✅ Yes | Requires ownership |

**Current Issue:** Most endpoints are HTML pages (render_template), not JSON APIs.

---

### 🏢 Company Routes (`/company`)
| Method | Endpoint | Purpose | Login Required | Extra Check |
|--------|----------|---------|-----------------|--------------|
| GET | `/company/dashboard` | Company dashboard | ✅ Yes | Must be company user |
| GET | `/company/search` | Search vacancies | ✅ Yes | Must be company user |

---

### 💼 Vacancy Routes (`/vacancies`)
| Method | Endpoint | Purpose | Login Required | Notes |
|--------|----------|---------|-----------------|-------|
| POST | `/vacancies/add` | Create vacancy | ✅ Yes | Needs: title, description, location, company_id |
| POST | `/vacancies/create` | Create vacancy (alt) | ✅ Yes | Similar to /add |
| GET | `/vacancies/` | List all vacancies | ❌ No | **JSON Response** ✅ |
| GET | `/vacancies` | List all vacancies (alt) | ❌ No | **JSON Response** ✅ |
| PUT | `/vacancies/update/<id>` | Update vacancy | ✅ Yes | |
| PUT | `/vacancies/<id>` | Update vacancy (alt) | ✅ Yes | |
| DELETE | `/vacancies/delete/<id>` | Delete vacancy | ✅ Yes | |
| DELETE | `/vacancies/<id>` | Delete vacancy (alt) | ✅ Yes | |

---

## ✅ Step 3: API Testing with Thunder Client

### First, Start Your Flask Server
```powershell
# In PowerShell
cd "E:\website main project"
& ".\venv\Scripts\Activate.ps1"
python app.py
```

Output should show:
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

---

### Test 1: GET /vacancies (No Login Required) ✅ WORKING
```
Method: GET
URL: http://localhost:5000/vacancies
Headers: (none needed)
Body: (empty)

Expected Response:
200 OK
[
  {
    "id": 1,
    "title": "Python Developer",
    "description": "...",
    "location": "...",
    "salary": 50000,
    "vacancy_type": "Full-time",
    "company_id": 1,
    "created_at": "2026-02-05T10:00:00"
  }
]
```

---

### Test 2: POST /applications/apply (No Login Required)
```
Method: POST
URL: http://localhost:5000/applications/apply
Headers: Content-Type: application/json
Body (JSON):
{
  "applicant_id": 1,
  "vacancy_id": 1
}

Expected Response:
201 Created
{
  "message": "Application submitted successfully",
  "application_id": 1
}

Possible Errors:
- 400: Missing required fields
- 409: Already applied for this vacancy
```

---

### Test 3: POST /vacancies/add (Login Required)
```
Method: POST
URL: http://localhost:5000/vacancies/add
Headers: 
  - Content-Type: application/json
Body (JSON):
{
  "title": "Senior Developer",
  "description": "5+ years experience",
  "location": "New York",
  "salary": 120000,
  "vacancy_type": "Full-time",
  "company_id": 1
}

Expected Response:
201 Created
{
  "message": "Vacancy created successfully"
}

Error:
401 Unauthorized (if not logged in)
{
  "error": "Authentication required"
}
```

---

## 🔧 Step 4: Check Your Blueprint Registration

Run this in Python terminal to verify blueprints are registered:

```python
from app import app

# See all registered blueprints and routes
for blueprint_name, blueprint_obj in app.blueprints.items():
    print(f"Blueprint: {blueprint_name}")
    
for rule in app.url_map.iter_rules():
    if rule.endpoint != 'static':
        print(f"{rule.methods} {rule.rule} → {rule.endpoint}")
```

Expected Output:
```
GET /auth/login → auth.login
POST /auth/login → auth.login
GET /auth/logout → auth.logout
POST /applications/apply → application.apply_for_vacancy
GET /applications/ → application.list_applications
POST /vacancies/add → vacancy.add_vacancy
GET /vacancies/ → vacancy.list_vacancies
...
```

---

## 🐛 Step 5: Common Errors & Fixes

### Error: "404 Not Found"
**Cause:** Wrong URL or blueprint not registered
**Fix:**
1. Check the exact URL from Step 3 above
2. Verify app.register_blueprint() is in app.py
3. Check url_prefix in Blueprint definition

### Error: "405 Method Not Allowed"
**Cause:** Using GET instead of POST (or vice versa)
**Fix:**
1. Use correct HTTP method (POST, GET, PUT, DELETE)
2. Check methods parameter in @blueprint.route()

### Error: "401 Unauthorized"
**Cause:** Route requires login but you didn't send session cookie
**Fix:**
1. First POST to `/auth/login` with credentials
2. Thunder Client will save the session automatically
3. Then use that session for protected routes

### Error: "Missing JSON body" or "400 Bad Request"
**Cause:** Not sending proper JSON data
**Fix:**
1. Set header: `Content-Type: application/json`
2. Send body as valid JSON (use proper quotes)
3. Check required fields match API docs

---

## 📊 Step 6: Verification Checklist for Day 5

### Routes Check
- [ ] `/vacancies` GET returns JSON list (no login needed)
- [ ] `/applications/apply` POST accepts JSON (no login needed)
- [ ] `/vacancies/add` POST requires login (returns 401 if not logged in)
- [ ] Blueprint URLs match this document

### Database Check
- [ ] Database has at least 1 vacancy
- [ ] Database has at least 1 applicant
- [ ] Tables are properly created (run check_database.py)

### JSON Responses
- [ ] `/vacancies` returns proper JSON (not HTML)
- [ ] `/applications/apply` returns proper JSON response
- [ ] Error messages are JSON format, not HTML

### Error Handling
- [ ] Missing fields return 400 with error message
- [ ] Duplicate application returns 409 (Conflict)
- [ ] Protected routes return 401 when not logged in

---

## 📝 Quick Test Commands

Copy and paste into Python terminal:

```python
# Check routes
from app import app
print("=== All Routes ===")
for rule in app.url_map.iter_rules():
    print(f"{rule.rule}")

# Test with app context
from app import app
from database.database import db
from models.vacancy import Vacancy

with app.app_context():
    # Check vacancies
    vacancies = Vacancy.query.all()
    print(f"Total vacancies: {len(vacancies)}")
    for v in vacancies:
        print(f"  - {v.title} (ID: {v.id})")
```

---

## ✅ Day 5 Completion Checklist

### Code Review
- [ ] All blueprints registered in app.py
- [ ] All routes have correct HTTP methods
- [ ] URL prefixes are correct
- [ ] JSON endpoints use jsonify()
- [ ] HTML endpoints use render_template()

### Testing
- [ ] At least 3 GET requests successful
- [ ] At least 2 POST requests successful
- [ ] No 404 or 405 errors
- [ ] Data correctly returned from database

### Documentation
- [ ] You can list all API endpoints
- [ ] You know which endpoints need login
- [ ] You know which endpoints return JSON
- [ ] You know the correct URL for each endpoint

### Ready for Submission
- [ ] Database is populated with test data
- [ ] All 4 blueprints are working
- [ ] No console errors when running app.py
- [ ] Can successfully make 5+ API calls with Thunder Client

---

## 🎓 Summary for Day 5

**What You Built:**
- Modular Flask app with 4 Blueprints
- RESTful API endpoints for job applications
- Protected routes with login requirements
- JSON responses for API clients

**What You Verified Today:**
- All routes are correctly registered
- All URLs follow the pattern: `base_url + blueprint_prefix + route_path`
- APIs return correct JSON responses
- Authentication works properly

**What You're Ready For:**
- Backend is functional and testable
- Can handle applicant and company users
- Database is integrated and working
- API can receive and store data

---

## 🆘 Still Having Issues?

If you encounter errors:

1. **Check Error Message First** - Read the full error output
2. **Verify Blueprint Registration** - Run verification command above
3. **Check Database** - Run check_database.py
4. **Check Models** - Make sure model fields match API requests
5. **Check app.py** - Ensure all blueprints are imported and registered

Good luck! 🚀
