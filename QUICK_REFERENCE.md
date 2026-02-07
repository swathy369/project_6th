# DAY 5 QUICK REFERENCE CARD

Print this or keep it handy while testing!

---

## 🚀 QUICK START (3 Steps)

### Step 1: Start Flask
```powershell
cd "E:\website main project"
& ".\venv\Scripts\Activate.ps1"
python app.py
```
✅ Wait for: `Running on http://127.0.0.1:5000`

### Step 2: Open Thunder Client
- Ctrl+Shift+P → "Thunder Client: New Request"
- OR Click Thunder Client icon in sidebar

### Step 3: Run Tests
See test sequence below

---

## 📋 TEST SEQUENCE

### Test 1: Server Running
```
GET http://localhost:5000/
Expected: "running successfully" (200)
```

### Test 2: Get Vacancies (No Login)
```
GET http://localhost:5000/vacancies
Expected: JSON array of 3 vacancies (200)
```

### Test 3: Apply for Job (No Login)
```
POST http://localhost:5000/applications/apply
Header: Content-Type: application/json
Body:
{
  "applicant_id": 1,
  "vacancy_id": 2
}
Expected: application_id returned (201)
```

### Test 4: Login
```
POST http://localhost:5000/auth/login
Header: Content-Type: application/json
Body:
{
  "email": "company@example.com",
  "password": "password123"
}
Expected: (200)
```

### Test 5: Create Vacancy (Need Login)
```
POST http://localhost:5000/vacancies/add
Header: Content-Type: application/json
Body:
{
  "title": "DevOps Engineer",
  "description": "CI/CD experience",
  "location": "Remote",
  "salary": 110000,
  "vacancy_type": "Full-time",
  "company_id": 1
}
Expected: "successfully" (201)
```

### Test 6: Verify New Vacancy
```
GET http://localhost:5000/vacancies
Expected: 4 vacancies now (200)
```

### Test 7: Update Vacancy (Need Login)
```
PUT http://localhost:5000/vacancies/1
Header: Content-Type: application/json
Body:
{
  "title": "Senior Python Developer (Updated)",
  "salary": 130000
}
Expected: "successfully" (200)
```

### Test 8: Delete Vacancy (Need Login)
```
DELETE http://localhost:5000/vacancies/4
Expected: "successfully" (200)
```

---

## 🎯 EXPECTED STATUS CODES

| Code | Meaning | Action |
|------|---------|--------|
| 200 | OK - Success | PASS |
| 201 | Created - New data added | PASS |
| 400 | Bad Request - Wrong data | Fix JSON body |
| 401 | Unauthorized - Not logged in | Login first |
| 404 | Not Found - Wrong URL | Check URL spelling |
| 405 | Method Not Allowed | Use correct HTTP method |
| 409 | Conflict - Duplicate data | Use different ID |

---

## 🔗 ALL API ENDPOINTS

**Auth:**
- POST /auth/login
- GET /auth/logout

**Vacancies:**
- GET /vacancies (no login needed)
- POST /vacancies/add (needs login)
- PUT /vacancies/<id> (needs login)
- DELETE /vacancies/<id> (needs login)

**Applications:**
- POST /applications/apply (no login needed)
- GET /applications/ (needs login)

**Company:**
- GET /company/dashboard (needs login)

---

## 🔑 TEST CREDENTIALS

**Company User:**
- Email: company@example.com
- Password: password123
- Role: company

**Applicant User:**
- Email: applicant@example.com
- Password: password123
- Role: applicant

---

## 📊 TEST DATA IDs

- Company ID: 1
- Applicant ID: 1
- Vacancy IDs: 1, 2, 3

---

## ✅ SUCCESS CHECKLIST

- [ ] Test 1: GET / → 200
- [ ] Test 2: GET /vacancies → 200 (3 items)
- [ ] Test 3: POST /applications/apply → 201
- [ ] Test 4: POST /auth/login → 200
- [ ] Test 5: POST /vacancies/add → 201
- [ ] Test 6: GET /vacancies → 200 (4 items)
- [ ] Test 7: PUT /vacancies/1 → 200
- [ ] Test 8: DELETE /vacancies/4 → 200

**All Passed?** ✅ **DAY 5 COMPLETE!**

---

## 🆘 QUICK FIXES

**"Cannot connect"**
→ Is Flask running? Check terminal for "Running on..."

**"404 Not Found"**
→ Check URL spelling and blueprint prefix

**"401 Unauthorized"**
→ Run Test 4 to login first

**"400 Bad Request"**
→ Check JSON formatting and required fields

**"409 Conflict"**
→ Try different vacancy ID

---

## 📝 HEADERS FOR JSON REQUESTS

For POST, PUT requests:
```
Key: Content-Type
Value: application/json
```

For GET, DELETE:
```
(No headers needed)
```

---

## 💾 RUN SAMPLE DATA SETUP

If database is empty:
```powershell
python setup_sample_data.py
```

---

## 🔍 INSPECT PROJECT

```powershell
python route_inspector.py
```

Shows all routes, blueprints, and database status.

---

## 📂 DOCUMENTATION FILES

- **DAY_5_FINAL_MENTORING_SESSION.md** ← Start here!
- **DAY_5_API_TESTING_GUIDE.md** - Full API reference
- **THUNDER_CLIENT_TESTING_GUIDE.md** - Testing guide
- **DAY_5_COMPLETION_GUIDE.md** - Learning concepts
- **DAY_5_STATUS_REPORT.md** - Current status
- **route_inspector.py** - Project inspection tool

---

## 🎓 WHAT YOU'VE BUILT

```
Flask Backend
├─ 4 Blueprints
├─ 18 API Routes
├─ Authentication System
├─ Database Integration
├─ JSON API Responses
└─ Full CRUD Operations
```

All working and tested! ✅

---

**Good luck! You've got this!** 🚀

