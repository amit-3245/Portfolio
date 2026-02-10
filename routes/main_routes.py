from flask import Blueprint, render_template

main_bp = Blueprint("main", __name__)

data = {
    "name": "Amit Sharma",
    "email": "as9898483@gmail.com",
    "phone": "9817028180",
    "linkedin": "https://www.linkedin.com/in/amit-sharma-b29b4a317/",
    "github": "https://github.com/amit-3245"
}

@main_bp.route("/")
def home():
    return render_template("index.html", data=data)

@main_bp.route("/education")
def education():
    return render_template("education.html", data=data)

@main_bp.route("/skills")
def skills():
    return render_template("skills.html", data=data)

@main_bp.route("/experience")
def experience():
    return render_template("experience.html", data=data)

@main_bp.route("/projects")
def projects():
    return render_template("projects.html", data=data)

@main_bp.route("/certifications")
def certifications():
    return render_template("certifications.html", data=data)

@main_bp.route("/contact")
def contact():
    return render_template("contact.html", data=data)   