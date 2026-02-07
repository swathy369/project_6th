# DAY 5 - FINAL MENTORING SESSION: Complete Testing & Verification Guide

## 🎓 Welcome to Your Full-Stack Development Mentoring Session!

**Your Role:** Backend Developer  
**Your Task:** Verify all APIs are working correctly for Day 5 submission  
**Your Tools:** Flask, Thunder Client, Python  
**Time:** 20-30 minutes

---

## ✅ CURRENT PROJECT STATUS (VERIFIED)

Your project inspection just completed:

```
BLUEPRINTS:    4/4 registered ✅
ROUTES:        18/18 registered ✅
DATABASE:      Connected, 3 vacancies, 2 users ✅
SAMPLE DATA:   Ready for testing ✅
AUTHENTICATION: System configured ✅
```

---

## 🚀 STEP 1: START YOUR FLASK SERVER (5 minutes)

### What is a Flask Server?
A **server** is a program that listens for requests and sends back responses.
When you run `python app.py`, Flask starts listening on `http://localhost:5000`.

### Start the Server:

```powershell
# Navigate to project
cd "E:\website main project"

# Activate virtual environment
& ".\venv\Scripts\Activate.ps1"

# Start Flask server
python app.py
```

### What You Should See:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### ⚠️ Important:
- **Don't close this terminal!** Your server needs to keep running
- Open a NEW terminal for other commands
- If you see errors, wait - Flask is loading dependencies

### Verify Server is Running:
Open browser and go to: `http://localhost:5000`  
You should see: `Website Main Project is running successfully!`

✅ **When you see this message, move to Step 2**

---

## 🔧 STEP 2: INSTALL THUNDER CLIENT (2 minutes)

### What is Thunder Client?
Thunder Client is a tool in VS Code that lets you send API requests easily.
It's like Postman, but built into VS Code.

### Install Thunder Client:
1. In VS Code, click on **Extensions** (4 squares icon on left)
2. Search: `Thunder Client`
3. Find the one by **Ranga Vadhineni**
4. Click **Install**
5. Wait for installation to complete

### Open Thunder Client:
1. Click the **Thunder Client icon** in left sidebar (looks like lightning bolt)
2. Click **"Create a new request"**
3. You should see a request builder window

✅ **When you see the request builder, move to Step 3**

---

## 📝 STEP 3: UNDERSTAND API TESTING (Concept - 3 minutes)

### What is an API?
An **API** (Application Programming Interface) is how programs talk to each other.
Your Flask app provides APIs that other programs can call.

### How Testing Works:

```
YOU (in Thunder Client)
    ↓
[Click SEND]
    ↓
HTTP REQUEST to Flask Server
    ↓
Flask Server processes request
    ↓
Flask returns RESPONSE
    ↓
YOU (see response in Thunder Client)
```

### The Three Important Parts:

1. **URL** - Where to send the request
   - Example: `http://localhost:5000/vacancies`

2. **Method** - What action to take
   - `GET` - Retrieve data
   - `POST` - Send data / Create something
   - `PUT` - Update something
   - `DELETE` - Remove something

3. **Body** - Data you're sending (only for POST/PUT)
   - Format: JSON (JavaScript Object Notation)
   - Example: `{"applicant_id": 1, "vacancy_id": 2}`

---

## ✅ STEP 4: RUN TEST SEQUENCE (15 minutes)

Follow these tests **in order**. Each one builds on the previous one.

### TEST 1: Verify Server Running (1 min)

**Why:** Confirms Flask is responding to requests

**Setup in Thunder Client:**
```
Method: GET
URL: http://localhost:5000/
Headers: (none)
Body: (empty)
```

**Action:** Click the **SEND** button

**Expected Response:**
```
Status: 200 OK
Body: Website Main Project is running successfully!
```

**What This Means:**
- ✅ Server is running
- ✅ Flask can receive and respond to requests

---

### TEST 2: Get All Vacancies - No Login Required (2 min)

**Why:** Tests GET API that returns JSON list

**Setup in Thunder Client:**
```
Method: GET
URL: http://localhost:5000/vacancies
Headers: (none)
Body: (empty)
```

**Action:** Click SEND

**Expected Response:**
```
Status: 200 OK
Body:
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
    ...
  },
  {
    "id": 3,
    "title": "Full Stack Developer",
    ...
  }
]
```

**What This Means:**
- ✅ GET method works
- ✅ API returns JSON format
- ✅ Database is connected
- ✅ You have 3 vacancies in database
- ✅ No login required for this endpoint

---

### TEST 3: Apply for a Vacancy - POST Request (2 min)

**Why:** Tests POST API that creates new data

**Setup in Thunder Client:**

```
Method: POST
URL: http://localhost:5000/applications/apply
Headers:
  - Key: Content-Type
    Value: application/json

Body (click JSON tab):
{
  "applicant_id": 1,
  "vacancy_id": 2
}
```

**How to Set Headers:**
1. Click the **Headers** tab
2. Click **Add**
3. Key: `Content-Type` | Value: `application/json`

**How to Set Body:**
1. Click the **Body** tab
2. Select **JSON** from dropdown
3. Paste the JSON above

**Action:** Click SEND

**Expected Response:**
```
Status: 201 Created
Body:
{
  "message": "Application submitted successfully",
  "application_id": 2
}
```

**What This Means:**
- ✅ POST method works
- ✅ Can send JSON data
- ✅ Can create new data in database
- ✅ API confirms creation with new ID
- ✅ No login required for applying

**If you get 409 Conflict:**
- This means applicant already applied to this vacancy
- Try vacancy ID 3 instead of 2:
  ```
  {
    "applicant_id": 1,
    "vacancy_id": 3
  }
  ```

---

### TEST 4: Login as Company - Required for Protected Routes (2 min)

**Why:** Tests authentication system. Some routes need login first.

**Setup in Thunder Client:**

```
Method: POST
URL: http://localhost:5000/auth/login
Headers:
  - Key: Content-Type
    Value: application/json

Body (JSON):
{
  "email": "company@example.com",
  "password": "password123"
}
```

**Action:** Click SEND

**Expected Response:**
```
Status: 200 OK
Body: (HTML login page)
```

**Important:** Thunder Client automatically saved your session!

**What This Means:**
- ✅ Authentication system works
- ✅ User login is successful
- ✅ Session cookie saved automatically
- ✅ You can now access protected routes

**Thunder Client Session Note:**
- When you login, Thunder Client stores the session cookie
- All future requests will include this cookie
- Flask knows you're logged in
- That's how protected routes know to allow you

---

### TEST 5: Create a New Vacancy - POST with Login (2 min)

**Why:** Tests protected route. Only logged-in company users can create vacancies.

**Setup in Thunder Client:**

```
Method: POST
URL: http://localhost:5000/vacancies/add
Headers:
  - Key: Content-Type
    Value: application/json

Body (JSON):
{
  "title": "DevOps Engineer",
  "description": "CI/CD pipelines, Docker, Kubernetes",
  "location": "Remote",
  "salary": 110000,
  "vacancy_type": "Full-time",
  "company_id": 1
}
```

**Action:** Click SEND

**Expected Response:**
```
Status: 201 Created
Body:
{
  "message": "Vacancy created successfully"
}
```

**What This Means:**
- ✅ Protected route works
- ✅ Login session was recognized
- ✅ Can POST to create new data
- ✅ Database updated successfully

**If you get 401 Unauthorized:**
- It means Flask doesn't recognize your session
- Solution: Go back to TEST 4 and login again
- Make sure Thunder Client shows the response as "200 OK"

---

### TEST 6: Verify New Vacancy in List (1 min)

**Why:** Confirms the database was actually updated

**Setup in Thunder Client:**
```
Method: GET
URL: http://localhost:5000/vacancies
Headers: (none)
Body: (empty)
```

**Action:** Click SEND

**Expected Response:**
```
Status: 200 OK
Body: JSON array with 4 vacancies
  - Senior Python Developer
  - Junior React Developer
  - Full Stack Developer
  - DevOps Engineer (the one we just created)
```

**What This Means:**
- ✅ New vacancy was saved to database
- ✅ GET method retrieves all data including new entry
- ✅ Database operations working correctly

---

### TEST 7: Update a Vacancy - PUT Method (1 min)

**Why:** Tests PUT method for updating existing data

**Setup in Thunder Client:**

```
Method: PUT
URL: http://localhost:5000/vacancies/1
Headers:
  - Key: Content-Type
    Value: application/json

Body (JSON):
{
  "title": "Senior Python Developer (Updated)",
  "salary": 130000,
  "description": "7+ years Python experience required"
}
```

**Action:** Click SEND

**Expected Response:**
```
Status: 200 OK
Body:
{
  "message": "Vacancy updated successfully"
}
```

**What This Means:**
- ✅ PUT method works
- ✅ Can update existing data
- ✅ Partial updates work (don't need all fields)

---

### TEST 8: Delete a Vacancy - DELETE Method (1 min)

**Why:** Tests DELETE method for removing data

**Setup in Thunder Client:**

```
Method: DELETE
URL: http://localhost:5000/vacancies/4
Headers: (none)
Body: (empty)
```

**Action:** Click SEND

**Expected Response:**
```
Status: 200 OK
Body:
{
  "message": "Vacancy deleted successfully"
}
```

**What This Means:**
- ✅ DELETE method works
- ✅ Can remove data from database
- ✅ All HTTP methods (GET, POST, PUT, DELETE) functional

---

## 📊 STEP 5: VERIFY YOUR RESULTS (2 minutes)

### Create a Results Checklist

After running all 8 tests, check off this list:

```
TEST RESULTS:

[ ] Test 1: GET / returns "running successfully" (200 OK)
[ ] Test 2: GET /vacancies returns JSON array (200 OK)
[ ] Test 3: POST /applications/apply creates application (201 Created)
[ ] Test 4: POST /auth/login succeeds (200 OK)
[ ] Test 5: POST /vacancies/add creates vacancy (201 Created)
[ ] Test 6: GET /vacancies shows 4 vacancies (200 OK)
[ ] Test 7: PUT /vacancies/1 updates successfully (200 OK)
[ ] Test 8: DELETE /vacancies/4 removes vacancy (200 OK)

RESULTS:
[ ] All 8 tests PASSED
[ ] No 404 errors
[ ] No 405 errors
[ ] No 401 errors (after login)
[ ] All responses are JSON or correct format
[ ] Database is working correctly
```

✅ **If all boxes are checked, CONGRATULATIONS! Your Day 5 is complete!**

---

## 🎓 STEP 6: UNDERSTAND WHAT YOU BUILT (3 minutes - Reading)

### Architecture Overview

```
USER / FRONTEND
    ↓
Thunder Client (simulating frontend)
    ↓
Flask Server (app.py)
    ↓
├─ auth_bp (/auth)
│  └─ POST /login - Authenticate user
│
├─ vacancy_bp (/vacancies)
│  ├─ GET / - List all jobs
│  ├─ POST /add - Create new job (needs login)
│  ├─ PUT /<id> - Update job (needs login)
│  └─ DELETE /<id> - Remove job (needs login)
│
├─ application_bp (/applications)
│  ├─ POST /apply - Apply for job
│  ├─ GET / - View my applications (needs login)
│  └─ DELETE /<id> - Cancel application (needs login)
│
└─ company_bp (/company)
   └─ GET /dashboard - Company dashboard (needs login)
       ↓
SQLAlchemy ORM
       ↓
SQLite Database
       ↓
Tables: users, companies, applicants, vacancies, applications
```

### What Each Component Does:

**Flask App (app.py)**
- Receives HTTP requests from clients
- Routes them to correct blueprint
- Sends responses back

**Blueprints**
- Organize routes into modules
- auth: User login/logout
- vacancy: Job listings management
- applications: Job applications
- company: Company features

**SQLAlchemy**
- Python library for database interaction
- Converts Python objects to database records
- Handles queries and relationships

**SQLite Database**
- Actually stores all the data
- Tables: users, vacancies, applications, etc.
- Data persists even after Flask restarts

**HTTP Methods**
- GET: Retrieve data (read-only)
- POST: Send data to create something new
- PUT: Update existing data
- DELETE: Remove data

---

## ❌ TROUBLESHOOTING: Common Issues & Fixes

### Issue: "Cannot connect to server"
**Symptoms:** Thunder Client shows "Failed to connect"
**Cause:** Flask server not running
**Fix:** 
1. Check terminal where you ran `python app.py`
2. Should show `Running on http://127.0.0.1:5000`
3. If not, run `python app.py` again

### Issue: "404 Not Found"
**Symptoms:** Response shows "The requested URL was not found on the server"
**Cause:** Wrong URL or route doesn't exist
**Fix:**
1. Check URL spelling carefully
2. Verify blueprint prefix is included
3. Examples:
   - ✅ `/vacancies` not `/vacancy`
   - ✅ `/applications/apply` not `/application/apply`

### Issue: "405 Method Not Allowed"
**Symptoms:** "The method is not allowed for the requested URL"
**Cause:** Using wrong HTTP method
**Fix:**
1. Check you're using correct method
2. Examples:
   - GET /vacancies ✅
   - POST /vacancies ❌ (should use POST /vacancies/add)
   - DELETE /vacancies ❌ (should use DELETE /vacancies/<id>)

### Issue: "401 Unauthorized"
**Symptoms:** "Authentication required"
**Cause:** Not logged in for protected route
**Fix:**
1. Run TEST 4 first to login
2. Make sure you see 200 OK response
3. Thunder Client saves session automatically
4. Try again

### Issue: "400 Bad Request" or "Missing data"
**Symptoms:** Response says data is missing
**Cause:** JSON body not formatted correctly or missing fields
**Fix:**
1. Make sure headers have `Content-Type: application/json`
2. Make sure all required fields are in JSON body
3. Use proper JSON formatting (quotes, commas, etc.)

### Issue: "409 Conflict" on /applications/apply
**Symptoms:** "Already applied"
**Cause:** Applicant already applied to this vacancy
**Fix:**
1. Use a different vacancy ID
2. Change JSON to:
   ```
   {
     "applicant_id": 1,
     "vacancy_id": 3
   }
   ```

---

## 📚 REFERENCE GUIDES

All your documentation is ready:

| Document | Use When |
|----------|----------|
| DAY_5_STATUS_REPORT.md | Want quick status overview |
| DAY_5_API_TESTING_GUIDE.md | Need complete API reference |
| THUNDER_CLIENT_TESTING_GUIDE.md | Testing with detailed examples |
| DAY_5_COMPLETION_GUIDE.md | Want to understand concepts deeply |
| route_inspector.py | Run `python route_inspector.py` for project inspection |

---

## ✅ FINAL CHECKLIST - Are You Done?

- [ ] Flask server running without errors
- [ ] Thunder Client installed in VS Code
- [ ] All 8 tests completed and passed
- [ ] Results documented
- [ ] No 404, 405, or 401 errors
- [ ] Database has 3+ vacancies
- [ ] Can login with company@example.com
- [ ] All HTTP methods work (GET, POST, PUT, DELETE)
- [ ] API responses in JSON format
- [ ] Understood the architecture

---

## 🎉 YOU'RE DONE!

Congratulations! You've completed Day 5!

**What You Accomplished:**
- ✅ Built modular Flask application with 4 Blueprints
- ✅ Created 18 API endpoints
- ✅ Integrated SQLite database
- ✅ Implemented user authentication
- ✅ Tested all endpoints successfully
- ✅ Verified data storage and retrieval

**You Can Now:**
- Submit Day 5 completion
- Start Day 6 (Frontend development)
- Build upon this solid backend
- Integrate with frontend frameworks

**Key Skills Demonstrated:**
- Full-stack development understanding
- API design and testing
- Database integration
- Authentication systems
- HTTP methods and status codes
- Debugging and troubleshooting

---

**Next Step:** Show your project to your mentor or instructor!

Share:
1. Your source code
2. Screenshots of Thunder Client tests
3. Database contents
4. These documentation files

**Good luck! You've built something great!** 🚀

