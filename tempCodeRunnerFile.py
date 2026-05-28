from flask import Flask, render_template, request, make_response
from xhtml2pdf import pisa
from io import BytesIO
import os
import pdfplumber

app = Flask(__name__)

# =========================
# UPLOAD FOLDER
# =========================

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# =========================
# HOME PAGE
# =========================

@app.route("/")
def home():

    return render_template("index.html")

# =========================
# RESUME BUILDER PAGE
# =========================

@app.route("/builder")
def builder():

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
# DOWNLOAD PDF
# =========================

@app.route("/download_resume", methods=["POST"])
def download_resume():

    name = request.form["name"]

    email = request.form["email"]

    phone = request.form["phone"]

    skills = request.form["skills"]

    education = request.form["education"]

    projects = request.form["projects"]

    experience = request.form["experience"]

    html = f"""
    <h1>{name}</h1>

    <p><b>Email:</b> {email}</p>

    <p><b>Phone:</b> {phone}</p>

    <hr>

    <h2>Skills</h2>

    <p>{skills}</p>

    <h2>Education</h2>

    <p>{education}</p>

    <h2>Projects</h2>

    <p>{projects}</p>

    <h2>Experience</h2>

    <p>{experience}</p>
    """

    pdf = BytesIO()

    pisa.CreatePDF(
        src=html,
        dest=pdf
    )

    response = make_response(
        pdf.getvalue()
    )

    response.headers[
        "Content-Type"
    ] = "application/pdf"

    response.headers[
        "Content-Disposition"
    ] = "attachment; filename=resume.pdf"

    return response

# =========================
# ATS ANALYZER
# =========================

@app.route("/upload", methods=["POST"])
def upload_file():

    # Check file

    if "resume" not in request.files:

        return "No file uploaded"

    file = request.files["resume"]

    # Check filename

    if file.filename == "":

        return "No selected file"

    # Save file

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    # =========================
    # EXTRACT PDF TEXT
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

    skills = [
        "Python",
        "Java",
        "SQL",
        "Flask",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Machine Learning",
        "AWS",
        "Docker",
        "Django",
        "TensorFlow"
    ]

    # =========================
    # JOB DESCRIPTION
    # =========================

    job_description = request.form.get(
        "job_description",
        ""
    )

    # =========================
    # RESUME SKILLS
    # =========================

    found_skills = []

    for skill in skills:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    # =========================
    # JOB DESCRIPTION SKILLS
    # =========================

    jd_skills = []

    for skill in skills:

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
    # SUGGESTIONS
    # =========================

    suggestions = []

    if ats_score < 50:

        suggestions.append(
            "Add more relevant technical skills."
        )

    if "AWS" not in found_skills:

        suggestions.append(
            "Learn AWS or cloud technologies."
        )

    if "Docker" not in found_skills:

        suggestions.append(
            "Add Docker projects."
        )

    if "React" not in found_skills:

        suggestions.append(
            "Frontend skills like React can improve opportunities."
        )

    # =========================
    # RETURN RESULT
    # =========================

    return render_template(
        "result.html",
        extracted_text=text,
        skills=found_skills,
        missing_skills=missing_skills,
        ats_score=ats_score,
        suggestions=suggestions
    )

# =========================
# RUN FLASK
# =========================

if __name__ == "__main__":

    app.run(debug=True)