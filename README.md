# Advanced Backend & Feature Engineering - FastAPI

## 📌 Project Overview

This project is a production-style backend application built using FastAPI.

It includes:

- JWT Authentication
- Role-Based Access Control (RBAC)
- Appointment Management
- Search & Filtering
- Pagination & Sorting
- File Upload Handling
- Background Tasks
- Global Exception Handling
- API Response Standardization
- Unit Testing with Pytest

---

# 🚀 Technologies Used

- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- Passlib (bcrypt)
- Pytest

---

# 📁 Project Structure

```bash
advanced_backend/
│
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── tests/
│   └── test_main.py
│
├── test.db
├── requirements.txt
└── README.md


🔐 Features Implemented
✅ Advanced Authentication
JWT Token Authentication
Password Hashing using bcrypt
Forgot Password Functionality
✅ Role-Based Access Control (RBAC)

Roles:

Admin
Doctor
Patient

Protected APIs using role validation.

✅ Appointment Management
Book appointments
Prevent double booking
Validate future time slots
Appointment status flow:
Pending
Approved
Rejected
Completed
✅ Search & Filtering
Search doctors by name
Search doctors by specialization
Filter appointments by:
date
status
user
✅ Pagination & Sorting

Implemented on listing APIs.

✅ File Upload Handling
Validate file type
Validate file size
Store metadata in database
✅ Background Tasks

Used FastAPI BackgroundTasks for async operations.

✅ API Response Standardization

Implemented consistent API response format.

✅ Global Exception Handling

Centralized error handling implemented.

✅ Unit Testing

Basic API testing implemented using pytest.