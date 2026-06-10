# Resume Analysis & Resume Builder Platform

A comprehensive Flask-based web application that enables users to build professional resumes, analyze ATS compatibility, identify skill gaps, and receive personalized career recommendations through an integrated resume management system.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![License](https://img.shields.io/badge/License-Educational-orange)

## Overview

The Resume Analysis & Resume Builder Platform is designed to assist students, fresh graduates, and professionals in creating ATS-friendly resumes and improving their chances of getting shortlisted during recruitment processes. The system provides resume management, ATS analysis, skill gap identification, and career recommendations through an easy-to-use web interface.

---

## Features

### User Authentication
- User Registration
- User Login
- Session Management
- Secure Logout

### Resume Builder
- Create professional resumes
- Select resume templates
- Save resume details to database
- Manage resumes through dashboard

### ATS Resume Analyzer
- Upload resumes in PDF format
- Extract text from uploaded resumes
- Detect technical skills automatically
- Compare resume content with job descriptions
- Calculate ATS compatibility score
- Generate resume grades
- Identify missing skills

### Career Recommendations
- Strength and weakness analysis
- Career guidance suggestions
- Skill improvement recommendations
- Project recommendations based on user profile

### Email Reports
- Generate ATS analysis reports
- Send reports directly to user email

---

## Technology Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite
- SQLAlchemy ORM

### Libraries
- PDFPlumber
- Flask-Mail
- Jinja2

---

## Project Structure

```bash
Resume-Analysis/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── profile.html
│   ├── builder.html
│   ├── generated_resume.html
│   ├── result.html
│   └── admin.html
│
├── uploads/
├── app.py
├── requirements.txt
├── README.md
└── resumeplatform.db
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/Chinmaya-cutm/Resume-Analysis-And-Resume-Builder.git
cd Resume-Analysis-And-Resume-Builder
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

---

## ATS Analysis Workflow

1. Upload Resume (PDF)
2. Extract Resume Text
3. Detect Technical Skills
4. Compare Resume with Job Description
5. Calculate ATS Score
6. Identify Missing Skills
7. Generate Recommendations
8. Display Results and Send Email Report

---

## Supported Skills

- Python
- Java
- SQL
- Flask
- HTML
- CSS
- JavaScript
- React
- AWS
- Docker
- Machine Learning
- Git
- Node.js
- MongoDB
- Linux

---

## Database Models

### User
- ID
- Username
- Password

### Resume
- ID
- Username
- Name
- Email
- Phone
- Skills
- Education
- Projects
- Experience
- Template

---

## Future Enhancements

- AI-Based Resume Optimization
- Cover Letter Generator
- Advanced ATS Analysis using NLP
- Resume PDF Export
- Job Recommendation System
- Interview Preparation Module
- Analytics Dashboard
- Resume Version Tracking
- Cloud Deployment

---

## Security Enhancements

- Password Hashing
- Role-Based Authentication
- Secure File Upload Validation
- Environment Variable Configuration
- CSRF Protection
- Enhanced Session Security

---

## Project Objectives

- Simplify professional resume creation
- Improve ATS compatibility
- Identify skill gaps
- Provide career-focused recommendations
- Increase job shortlisting opportunities
- Deliver an integrated resume management solution

---

## Author

**Chinmaya Sahu**  
Bachelor of Technology (B.Tech)  
Computer Science & Engineering

GitHub: https://github.com/Chinmaya-cutm

---

## License

This project is developed for educational, academic, and portfolio purposes. It may be modified and extended for learning, research, and personal development.
