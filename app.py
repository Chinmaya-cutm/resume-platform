from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import session

from flask_mail import Mail
from flask_mail import Message

from flask_sqlalchemy import SQLAlchemy

import os
import pdfplumber

app = Flask(__name__)

# =========================
# SECRET KEY
# =========================

app.secret_key = "resumeplatform"

# =========================
# DATABASE CONFIG
# =========================

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///resumeplatform.db"

db = SQLAlchemy(app)

# =========================
# MAIL CONFIG
# =========================

app.config["MAIL_SERVER"] = "smtp.gmail.com"

app.config["MAIL_PORT"] = 587

app.config["MAIL_USE_TLS"] = True

app.config["MAIL_USERNAME"] = "majorprojectsem920@gmail.com"

app.config["MAIL_PASSWORD"] = "efxn pvhf qcnr jndy"

mail = Mail(app)

# =========================
# UPLOAD FOLDER
# =========================

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# =========================
# USER MODEL
# =========================

class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(100),
        nullable=False
    )

# =========================
# RESUME MODEL
# =========================

class Resume(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100)
    )

    name = db.Column(
        db.String(100)
    )

    email = db.Column(
        db.String(100)
    )

    phone = db.Column(
        db.String(100)
    )

    skills = db.Column(
        db.Text
    )

    education = db.Column(
        db.Text
    )

    projects = db.Column(
        db.Text
    )

    experience = db.Column(
        db.Text
    )

    template = db.Column(
        db.String(50)
    )

# =========================
# HOME
# =========================

@app.route("/")
def home():

    if not session.get("user"):

        return redirect("/login")

    return render_template("index.html")

# =========================
# LOGIN
# =========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        user = User.query.filter_by(
            username=username
        ).first()

        if user and user.password == password:

            session["user"] = username

            return redirect("/")

        return "Invalid Username or Password"

    return render_template("login.html")

# =========================
# REGISTER
# =========================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        existing_user = User.query.filter_by(
            username=username
        ).first()

        if existing_user:

            return "Username already exists"

        new_user = User(

            username=username,

            password=password
        )

        db.session.add(new_user)

        db.session.commit()

        session["user"] = username

        return redirect("/")

    return render_template("register.html")

# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")

# =========================
# PROFILE
# =========================

@app.route("/profile")
def profile():

    if not session.get("user"):

        return redirect("/login")

    return render_template("profile.html")

# =========================
# ADMIN PANEL
# =========================

@app.route("/admin")
def admin():

    return render_template("admin.html")

# =========================
# DASHBOARD
# =========================

@app.route("/dashboard")
def dashboard():

    if not session.get("user"):

        return redirect("/login")

    resumes = Resume.query.filter_by(
        username=session["user"]
    ).all()

    return render_template(

        "dashboard.html",

        resumes=resumes
    )

# =========================
# RESUME BUILDER
# =========================

@app.route("/builder")
def builder():

    if not session.get("user"):

        return redirect("/login")

    return render_template("builder.html")

# =========================
# GENERATE RESUME
# =========================

@app.route("/generate_resume", methods=["POST"])
def generate_resume():

    name = request.form["name"]

    email = request.form["email"]

    phone = request.form["phone"]

    skills = request.form["skills"]

    education = request.form["education"]

    projects = request.form["projects"]

    experience = request.form["experience"]

    template = request.form["template"]

    # SAVE TO DATABASE

    new_resume = Resume(

        username=session["user"],

        name=name,

        email=email,

        phone=phone,

        skills=skills,

        education=education,

        projects=projects,

        experience=experience,

        template=template
    )

    db.session.add(new_resume)

    db.session.commit()

    return render_template(

        "generated_resume.html",

        name=name,

        email=email,

        phone=phone,

        skills=skills,

        education=education,

        projects=projects,

        experience=experience,

        template=template
    )

# =========================
# ATS ANALYZER
# =========================

@app.route("/upload", methods=["POST"])
def upload_file():

    if "resume" not in request.files:

        return "No file uploaded"

    file = request.files["resume"]

    if file.filename == "":

        return "No selected file"

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    # =========================
    # EXTRACT TEXT
    # =========================

    text = ""

    with pdfplumber.open(filepath) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text

    # =========================
    # SKILLS DATABASE
    # =========================

    skills_database = [

        "Python",
        "Java",
        "SQL",
        "Flask",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "AWS",
        "Docker",
        "Machine Learning",
        "Git",
        "Node.js",
        "MongoDB",
        "Linux"
    ]

    # =========================
    # JOB DESCRIPTION
    # =========================

    job_description = request.form.get(
        "job_description",
        ""
    )

    # =========================
    # FOUND SKILLS
    # =========================

    found_skills = []

    for skill in skills_database:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    # =========================
    # JD SKILLS
    # =========================

    jd_skills = []

    for skill in skills_database:

        if skill.lower() in job_description.lower():

            jd_skills.append(skill)

    # =========================
    # MISSING SKILLS
    # =========================

    missing_skills = []

    for skill in jd_skills:

        if skill not in found_skills:

            missing_skills.append(skill)

    # =========================
    # ATS SCORE
    # =========================

    matched = 0

    for skill in jd_skills:

        if skill in found_skills:

            matched += 1

    if len(jd_skills) > 0:

        ats_score = int(
            (matched / len(jd_skills)) * 100
        )

    else:

        ats_score = 0

    # =========================
    # GRADE
    # =========================

    if ats_score >= 90:

        grade = "A"

    elif ats_score >= 75:

        grade = "B"

    elif ats_score >= 50:

        grade = "C"

    else:

        grade = "D"

    # =========================
    # STRENGTHS
    # =========================

    strengths = []

    if len(found_skills) >= 5:

        strengths.append(
            "Strong technical skillset."
        )

    if "Python" in found_skills:

        strengths.append(
            "Python skills detected."
        )

    if "React" in found_skills:

        strengths.append(
            "Frontend skills detected."
        )

    # =========================
    # WEAKNESSES
    # =========================

    weaknesses = []

    if len(found_skills) < 3:

        weaknesses.append(
            "Very few technical skills detected."
        )

    if missing_skills:

        weaknesses.append(
            "Important job skills are missing."
        )

    # =========================
    # SMART AI SUGGESTIONS
    # =========================

    suggestions = []

    career_advice = []

    project_recommendations = []

    # LOW SCORE

    if ats_score < 50:

        suggestions.append(
            "Your resume has low ATS compatibility."
        )

        suggestions.append(
            "Add more job-relevant keywords."
        )

        career_advice.append(
            "Focus on improving technical projects."
        )

    # MID SCORE

    elif ats_score < 75:

        suggestions.append(
            "Resume is moderately optimized."
        )

        suggestions.append(
            "Improve project descriptions."
        )

        career_advice.append(
            "Add measurable achievements."
        )

    # HIGH SCORE

    else:

        suggestions.append(
            "Excellent ATS optimization."
        )

        suggestions.append(
            "Resume matches most job requirements."
        )

        career_advice.append(
            "Start applying for advanced roles."
        )

    # SKILL ANALYSIS

    if "AWS" not in found_skills:

        suggestions.append(
            "Learn AWS Cloud technologies."
        )

        project_recommendations.append(
            "Build cloud deployment projects."
        )

    if "Docker" not in found_skills:

        suggestions.append(
            "Add Docker experience."
        )

        project_recommendations.append(
            "Create containerized applications."
        )

    if "React" not in found_skills:

        suggestions.append(
            "Frontend skills are missing."
        )

        project_recommendations.append(
            "Build React frontend projects."
        )

    if "Machine Learning" not in found_skills:

        project_recommendations.append(
            "Build AI/ML projects."
        )

    if "Git" not in found_skills:

        suggestions.append(
            "Add GitHub portfolio links."
        )

    # =========================
    # FINAL RESULT
    # =========================

    return render_template(

        "result.html",

        extracted_text=text,

        skills=found_skills,

        missing_skills=missing_skills,

        ats_score=ats_score,

        grade=grade,

        suggestions=suggestions,

        strengths=strengths,

        weaknesses=weaknesses,

        career_advice=career_advice,

        project_recommendations=project_recommendations
    )

# =========================
# EMAIL ROUTE
# =========================

@app.route("/send_email", methods=["POST"])
def send_email():

    user_email = request.form["email"]

    ats_score = request.form["ats_score"]

    grade = request.form["grade"]

    msg = Message(

        "ATS Resume Analysis Report",

        sender=app.config["MAIL_USERNAME"],

        recipients=[user_email]
    )

    msg.body = f"""

Your ATS Resume Report

ATS Score: {ats_score}%

Resume Grade: {grade}

Improve your resume by adding
more relevant technical skills.

"""

    mail.send(msg)

    return "Email Sent Successfully"

# =========================
# CREATE DATABASE
# =========================

with app.app_context():

    db.create_all()

# =========================
# RUN APP
# =========================

if __name__ == "__main__":

    app.run(debug=True)