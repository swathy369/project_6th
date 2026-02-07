# API Testing Guide - Thunder Client for Day 5

## Setup Before Testing

### 1. Start Your Flask Server
```powershell
cd "E:\website main project"
& ".\venv\Scripts\Activate.ps1"
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

### 2. Open Thunder Client
- In VS Code, click on Thunder Client icon in the left sidebar
- Or use: Ctrl+Shift+P → "Thunder Client: New Request"

---

## TEST SEQUENCE (Do these in order)

### ✅ TEST 1: Check Home Route (Verify Server Running)

**Setup:**
- Method: `GET`
- URL: `http://localhost:5000/`
- Headers: (none needed)
- Body: (empty)

**Click Send**

**Expected Response:**
```
Status: 200 OK
Body:
Website Main Project is running successfully!
```

✅ If you see this, your server is working!

---

### ✅ TEST 2: List All Vacancies (No Login Required) - API Returns JSON

**Setup:**
- Method: `GET`
- URL: `http://localhost:5000/vacancies`
- Headers: (none needed)
- Body: (empty)

**Click Send**

**Expected Response:**
```
Status: 200 OK
Body (JSON):
[
  {
    "id": 1,
    "title": "Senior Python Developer",
    "description": "5+ years Python experience, Flask/Django expertise",
    "location": "San Francisco, CA",
    "salary": 120000,
    "vacancy_type": "Full-time",
    "company_id": 1,
    "created_at": "2026-02-05T..."
  },
  {
    "id": 2,
    "title": "Junior React Developer",
    "description": "Entry-level React position, strong JavaScript skills",
    "location": "New York, NY",
    "salary": 75000,
    "vacancy_type": "Full-time",
    "company_id": 1,
    "created_at": "2026-02-05T..."
  },
  ...
]
```

✅ This confirms your Vacancy API is working!

---

### ✅ TEST 3: Apply for a Vacancy (No Login Required) - POST Request

**Setup:**
- Method: `POST`
- URL: `http://localhost:5000/applications/apply`
- Headers: Set `Content-Type: application/json`
  - Click "Headers" tab
  - Key: `Content-Type`
  - Value: `application/json`
- Body: Click "JSON" and paste:

```json
{
  "applicant_id": 1,
  "vacancy_id": 2
}
```

**Click Send**

**Expected Response:**
```
Status: 201 Created
Body (JSON):
{
  "message": "Application submitted successfully",
  "application_id": 2
}
```

✅ This confirms POST /applications/apply is working!

**What if you get 409?**
- Error: `{"message": "Already applied"}`
- This means this applicant already applied to this vacancy
- Solution: Try a different vacancy ID (use 2 or 3 instead of 1)

---

### ✅ TEST 4: Login as Company User (Required for Protected Routes)

**Setup:**
- Method: `POST`
- URL: `http://localhost:5000/auth/login`
- Headers: `Content-Type: application/json`
- Body (JSON):

```json
{
  "email": "company@example.com",
  "password": "password123"
}
```

**Click Send**

**Expected Response:**
```
Status: 200 OK
Body (HTML page with login confirmation)
```

**Important:** Thunder Client will automatically save the session cookie!

✅ Now you're logged in. The next tests will use this session.

---

### ✅ TEST 5: Create a New Vacancy (Requires Login)

**Setup:**
- Method: `POST`
- URL: `http://localhost:5000/vacancies/add`
- Headers: `Content-Type: application/json`
- Body (JSON):

```json
{
  "title": "DevOps Engineer",
  "description": "CI/CD, Docker, Kubernetes experience",
  "location": "Remote",
  "salary": 110000,
  "vacancy_type": "Full-time",
  "company_id": 1
}
```

**Click Send**

**Expected Response:**
```
Status: 201 Created
Body (JSON):
{
  "message": "Vacancy created successfully"
}
```

✅ This confirms protected POST /vacancies/add is working!

**If you get 401 Unauthorized:**
- You're not logged in
- Go back and run TEST 4 first (Login)
- Make sure Thunder Client saved the session

---

### ✅ TEST 6: List Vacancies Again (Should Show New One)

Same as TEST 2:
- Method: `GET`
- URL: `http://localhost:5000/vacancies`
- Headers: (none)
- Body: (empty)

**Expected Response:**
```
Status: 200 OK
Body: JSON array with 4 vacancies (including the new "DevOps Engineer" one)
```

---

### ✅ TEST 7: Update a Vacancy (Requires Login)

**Setup:**
- Method: `PUT`
- URL: `http://localhost:5000/vacancies/1`
- Headers: `Content-Type: application/json`
- Body (JSON):

```json
{
  "title": "Senior Python Developer (Updated)",
  "salary": 130000,
  "description": "6+ years Python experience with FastAPI"
}
```

**Click Send**

**Expected Response:**
```
Status: 200 OK
Body (JSON):
{
  "message": "Vacancy updated successfully"
}
```

---

### ✅ TEST 8: Delete a Vacancy (Requires Login)

**Setup:**
- Method: `DELETE`
- URL: `http://localhost:5000/vacancies/4`
- Headers: (none needed)
- Body: (empty)

**Click Send**

**Expected Response:**
```
Status: 200 OK
Body (JSON):
{
  "message": "Vacancy deleted successfully"
}
```

---

## Testing Summary Table

| # | Test | Method | URL | Login | Expected Status | What It Tests |
|---|------|--------|-----|-------|-----------------|---------------|
| 1 | Home Route | GET | `/` | No | 200 | Server is running |
| 2 | List Vacancies | GET | `/vacancies` | No | 200 | API returns JSON list |
| 3 | Apply for Job | POST | `/applications/apply` | No | 201 | POST creates data |
| 4 | Login | POST | `/auth/login` | No | 200 | Authentication works |
| 5 | Create Vacancy | POST | `/vacancies/add` | Yes | 201 | Protected route works |
| 6 | List Vacancies | GET | `/vacancies` | No | 200 | Database updated |
| 7 | Update Vacancy | PUT | `/vacancies/1` | Yes | 200 | PUT method works |
| 8 | Delete Vacancy | DELETE | `/vacancies/4` | Yes | 200 | DELETE method works |

---

## Common Error Messages & Fixes

### 404 Not Found
```
{
  "error": "The requested URL was not found on the server."
}
```
**Fix:** Check your URL spelling and HTTP method

### 405 Method Not Allowed
```
{
  "error": "The method is not allowed for the requested URL."
}
```
**Fix:** Use the correct method (GET, POST, PUT, DELETE)

### 401 Unauthorized
```
{
  "error": "The server could not verify that you are authorized to access the URL requested."
}
```
**Fix:** You need to login first (run TEST 4)

### 400 Bad Request
```
{
  "error": "Missing data"
}
```
**Fix:** Check your JSON body has all required fields

### 409 Conflict
```
{
  "message": "Already applied"
}
```
**Fix:** Can't apply twice to same vacancy. Use a different vacancy ID.

---

## Thunder Client Tips

### Tip 1: Save Requests
- Click the "Save" button after creating a request
- Name it (e.g., "GET Vacancies")
- You can reuse it later

### Tip 2: Use Variables
Instead of typing the full URL each time:
- Go to Variables tab
- Add: `baseUrl = http://localhost:5000`
- In requests, use: `{{baseUrl}}/vacancies`

### Tip 3: Session Management
- Thunder Client automatically saves cookies
- When you login, the session persists for other requests
- Click "Clear Session" if you want to logout

### Tip 4: View Response Details
- Click "Response" tab to see:
  - Status code
  - Response body (JSON/HTML)
  - Headers
  - Time taken

### Tip 5: Format JSON
- Click "Beautify" to format ugly JSON responses
- Makes it easier to read

---

## Day 5 Testing Checklist

- [ ] TEST 1: Server is running (200 OK)
- [ ] TEST 2: /vacancies returns 3-4 vacancies (200 OK, JSON)
- [ ] TEST 3: Can apply for vacancy (201 Created, application_id returned)
- [ ] TEST 4: Can login as company (200 OK, session saved)
- [ ] TEST 5: Can create vacancy when logged in (201 Created)
- [ ] TEST 6: New vacancy appears in list (200 OK, 4+ items)
- [ ] TEST 7: Can update vacancy when logged in (200 OK)
- [ ] TEST 8: Can delete vacancy when logged in (200 OK)
- [ ] All responses are JSON format (not HTML)
- [ ] No 404 or 405 errors

---

## Next Steps

If all tests pass:

1. ✅ Your blueprints are working correctly
2. ✅ Your routes are properly registered
3. ✅ Your APIs return correct data format
4. ✅ Your authentication works
5. ✅ Your database is connected and working

**You're ready for Day 5 submission!** 🎉

---

## Troubleshooting Quick Reference

| Issue | Solution |
|-------|----------|
| "Cannot connect to server" | Start Flask app with `python app.py` |
| "404 Not Found on /vacancies" | Check Blueprint registration in app.py |
| "401 Unauthorized" | Login first with TEST 4 |
| "Cannot get JSON, getting HTML" | Check Content-Type header is set |
| "Connection refused" | Flask server is not running |
| "Wrong database" | Run `setup_sample_data.py` first |

