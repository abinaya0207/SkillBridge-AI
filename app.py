
import os
import hashlib

from dotenv import load_dotenv
from db_connection import DB_BACKEND
from email_validator import validate_email, EmailNotValidError

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    send_file,
    abort,
    jsonify,
    session
)

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from flask_wtf.csrf import CSRFProtect, CSRFError

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from auth import (
    init_auth_db,
    register_user,
    authenticate_user,
    get_user_by_id
)

from demo import load_demo_data, DEMO_RESUME, DEMO_JOB_DESCRIPTION
from resume_parser import extract_text
from skill_analyzer import analyze_gap
from recommendations import recommend_projects
from roadmap import generate_roadmap
from ai_analyzer import analyze_ai
from interview import generate_interview_questions
from report_generator import generate_pdf_report

from security import (
    validate_inputs,
    add_security_headers,
    MAX_FILE_SIZE
)

from database import (
    init_db,
    save_analysis,
    get_history,
    get_statistics,
    delete_analysis,
    get_analysis,
    init_practice_db,
    save_practice_progress,
    get_practice_progress
)


# APPLICATION CONFIGURATION

load_dotenv()

app = Flask(__name__)

secret_key = os.getenv("SECRET_KEY")

if not secret_key or len(secret_key) < 32:
    raise RuntimeError(
        "Configure a secure SECRET_KEY in your .env file."
    )

app.config["SECRET_KEY"] = secret_key
app.config["SESSION_COOKIE_NAME"] = "skillbridge_" + DB_BACKEND
app.config["SECRET_KEY"] = hashlib.sha256((secret_key + ":" + DB_BACKEND).encode()).hexdigest()

app.config["MAX_CONTENT_LENGTH"] = (
    MAX_FILE_SIZE + 256 * 1024
)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.config["SESSION_COOKIE_SECURE"] = (
    os.getenv("COOKIE_SECURE", "0") == "1"
)


# INITIALIZE SECURITY

csrf = CSRFProtect(app)

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

login_manager.session_protection = "strong"

limiter = Limiter(
    key_func=get_remote_address,
    app=app,
    storage_uri="memory://"
)


# INITIALIZE DATABASE

init_db()
init_practice_db()
app.logger.info("Database backend: %s", DB_BACKEND)


# LOAD LOGGED-IN USER

@login_manager.user_loader
def load_user(user_id):

    try:
        return get_user_by_id(int(user_id))

    except (ValueError, TypeError):
        return None


# SECURITY HEADERS

@app.after_request
def secure_response(response):

    return add_security_headers(response)


# USER REGISTRATION

@app.route("/register", methods=["GET", "POST"])
@limiter.limit("5 per minute", methods=["POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("home"))

    error = None

    if request.method == "POST":

        name = request.form.get("name", "").strip()

        email = request.form.get("email", "").strip()

        password = request.form.get("password", "")

        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if not name or len(name) > 100:

            error = "Please enter a valid name."

        elif not email or len(email) > 254:

            error = "Please enter a valid email address."

        elif len(password) < 12 or len(password) > 128:

            error = (
                "Password must contain "
                "12 to 128 characters."
            )

        elif password != confirm_password:

            error = "Passwords do not match."

        else:

            try:

                email = validate_email(
                    email,
                    check_deliverability=False
                ).normalized.lower()

            except EmailNotValidError:

                error = "Please enter a valid email address."

        if error is None:

            success = register_user(
                name,
                email,
                password
            )

            if success:

                return redirect(
                    url_for("login", registered=1),
                    code=303
                )

            error = (
                "Unable to create account. "
                "Try signing in or use another email."
            )

    return render_template(
        "register.html",
        error=error
    )


# USER LOGIN

@app.route("/login", methods=["GET", "POST"])
@limiter.limit("10 per minute", methods=["POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("home"))

    error = None
    message = None

    if request.args.get("registered") == "1":

        message = (
            "Account created successfully. "
            "Please sign in."
        )

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get("password", "")

        user = None

        if (
            email
            and len(email) <= 254
            and password
            and len(password) <= 128
        ):

            try:

                email = validate_email(
                    email,
                    check_deliverability=False
                ).normalized.lower()

                user = authenticate_user(
                    email,
                    password
                )

            except EmailNotValidError:
                pass

        if user:

            session.clear()

            login_user(user, remember=False)

            return redirect(
                url_for("home"),
                code=303
            )

        error = "Invalid email or password."

    return render_template(
        "login.html",
        error=error,
        message=message
    )


# USER LOGOUT

@app.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    session.clear()

    return redirect(
        url_for("login"),
        code=303
    )


# PREPARE INTERVIEW QUESTIONS

def prepare_questions(matched, missing):

    questions = generate_interview_questions(
        matched,
        missing
    )

    for question in questions:

        unique_text = (
            question["skill"]
            + "|"
            + question["question"]
        )

        question["id"] = hashlib.sha256(
            unique_text.encode("utf-8")
        ).hexdigest()

    return questions


# RESTORE SAVED ANALYSIS

def restore_result(record):

    if record.get("result") is not None:

        return record["result"]

    matched = record["matched_skills"]
    missing = record["missing_skills"]

    return {

        "matched": matched,
        "missing": missing,
        "extra": [],
        "resume_skills": matched,

        "required_skills": sorted(
            set(matched + missing)
        ),

        "score": record["skill_score"],

        "total_required": len(
            set(matched + missing)
        ),

        "total_matched": len(matched),
        "total_missing": len(missing),

        "legacy_record": True

    }


# RESTORE AI RESULTS

def restore_ai_result(record):

    if record.get("ai_result") is not None:

        return record["ai_result"]

    return {

        "tfidf_score": record["tfidf_score"],

        "semantic_score": record["semantic_score"],

        "summary": (
            "The original saved AI similarity "
            "scores are displayed."
        ),

        "semantic_error": None

    }


# MAIN APPLICATION

@app.route("/", methods=["GET", "POST"])
@login_required
@limiter.limit("5 per minute", methods=["POST"])
def home():

    user_id = int(current_user.id)

    resume_text = None
    jd = ""
    error = None
    result = None
    projects = []
    roadmaps = []
    ai_result = None
    interview_questions = []
    practiced_questions = set()
    job_role = ""
    analysis_id = None
    initial_page = "analyzer"

    if request.method == "POST":

        resume = request.files.get("resume")

        jd = request.form.get("jd", "").strip()

        job_role = request.form.get(
            "job_role", ""
        ).strip()

        error = validate_inputs(
            resume,
            job_role,
            jd
        )

        if error is None:

            try:

                resume_text = extract_text(resume)

            except ValueError as exception:

                error = str(exception)

        if error is None and resume_text:

            try:

                result = analyze_gap(
                    resume_text,
                    jd
                )

                ai_result = analyze_ai(
                    resume_text,
                    jd
                )

                analysis_id = save_analysis(
                    user_id,
                    job_role,
                    result,
                    ai_result
                )

                return redirect(

                    url_for(
                        "home",
                        analysis_id=analysis_id,
                        page="dashboard"
                    ),

                    code=303

                )

            except Exception as exception:

                app.logger.error(
                    "Resume analysis failed: %s",
                    type(exception).__name__
                )

                error = (
                    "Unable to complete the analysis. "
                    "Please try again."
                )

                result = None
                ai_result = None

    elif request.args.get("analysis_id") is not None:

        analysis_id = request.args.get(
            "analysis_id",
            type=int
        )

        if analysis_id is None:
            abort(400)

        record = get_analysis(
            analysis_id,
            user_id
        )

        if record is None:
            abort(404)

        job_role = record["job_role"]

        result = restore_result(record)

        ai_result = restore_ai_result(record)

        projects = recommend_projects(
            result["missing"]
        )

        roadmaps = generate_roadmap(
            result["missing"]
        )

        interview_questions = prepare_questions(
            result["matched"],
            result["missing"]
        )

        practiced_questions = get_practice_progress(
            analysis_id,
            user_id
        )

        requested_page = request.args.get(
            "page",
            "dashboard"
        )

        allowed_pages = {

            "dashboard",
            "analyzer",
            "skills",
            "insights",
            "projects",
            "roadmap",
            "interview",
            "history",
            "details"

        }

        initial_page = (

            requested_page

            if requested_page in allowed_pages

            else "dashboard"

        )

    elif request.args.get("page") == "history":

        initial_page = "history"

    history = get_history(user_id)

    statistics = get_statistics(user_id)

    return render_template(

        "index.html",

        resume_text=resume_text,
        jd=jd,
        error=error,
        result=result,
        projects=projects,
        roadmaps=roadmaps,
        ai_result=ai_result,
        interview_questions=interview_questions,
        practiced_questions=practiced_questions,
        history=history,
        statistics=statistics,
        job_role=job_role,
        initial_page=initial_page,
        analysis_id=analysis_id,
        user_name=current_user.name

    )


# SAVE INTERVIEW PROGRESS

@app.route("/save-progress", methods=["POST"])
@login_required
@limiter.limit("120 per minute")
def save_progress():

    user_id = int(current_user.id)

    data = request.get_json(silent=True)

    if not isinstance(data, dict):

        return jsonify({
            "success": False,
            "message": "Invalid request"
        }), 400

    analysis_id = data.get("analysis_id")
    question_id = data.get("question_id")
    practiced = data.get("practiced")

    if (

        type(analysis_id) is not int

        or analysis_id <= 0

        or not isinstance(question_id, str)

        or len(question_id) != 64

        or type(practiced) is not bool

    ):

        return jsonify({
            "success": False,
            "message": "Invalid progress data"
        }), 400

    record = get_analysis(
        analysis_id,
        user_id
    )

    if record is None:

        return jsonify({
            "success": False,
            "message": "Analysis not found"
        }), 404

    questions = prepare_questions(

        record["matched_skills"],
        record["missing_skills"]

    )

    valid_ids = {
        question["id"]
        for question in questions
    }

    if question_id not in valid_ids:

        return jsonify({
            "success": False,
            "message": "Invalid question"
        }), 400

    saved = save_practice_progress(

        analysis_id,
        question_id,
        practiced,
        user_id

    )

    if not saved:

        return jsonify({
            "success": False,
            "message": "Analysis not found"
        }), 404

    return jsonify({

        "success": True,

        "message": "Progress saved"

    })


# DELETE ANALYSIS

@app.route(
    "/delete-analysis/<int:analysis_id>",
    methods=["POST"]
)
@login_required
def remove_analysis(analysis_id):

    user_id = int(current_user.id)

    deleted = delete_analysis(
        analysis_id,
        user_id
    )

    if not deleted:
        abort(404)

    return redirect(

        url_for(
            "home",
            page="history"
        ),

        code=303

    )


# DOWNLOAD PDF REPORT

@app.route("/download-report/<int:analysis_id>")
@login_required
def download_report(analysis_id):

    user_id = int(current_user.id)

    record = get_analysis(
        analysis_id,
        user_id
    )

    if record is None:
        abort(404)

    projects = recommend_projects(
        record["missing_skills"]
    )

    roadmaps = generate_roadmap(
        record["missing_skills"]
    )

    pdf_buffer = generate_pdf_report(

        record,
        projects,
        roadmaps

    )

    return send_file(

        pdf_buffer,

        mimetype="application/pdf",

        as_attachment=True,

        download_name=(
            f"SkillBridge_Report_{analysis_id}.pdf"
        )

    )


# READ-ONLY GUEST DEMO (no account or database writes)
@app.route("/demo")
@limiter.limit("30 per minute")
def guest_demo():
    data = load_demo_data()
    result = data["result"]
    return render_template(
        "index.html", guest_mode=True, user_name="Guest",
        result=result, ai_result=data["ai_result"],
        job_role=data["job_role"], initial_page="dashboard",
        projects=recommend_projects(result["missing"]),
        roadmaps=generate_roadmap(result["missing"]),
        interview_questions=prepare_questions(result["matched"], result["missing"]),
        practiced_questions=set(), history=[],
        statistics={"total": 0, "average": None, "best": None},
        analysis_id=None, error=None, jd=DEMO_JOB_DESCRIPTION,
        resume_text=DEMO_RESUME
    )


@app.route("/demo/report")
@limiter.limit("10 per minute")
def guest_report():
    data = load_demo_data()
    result, ai = data["result"], data["ai_result"]
    record = {
        "id": 0, "job_role": data["job_role"] + " (Fictional Demo)",
        "created_at": "Precomputed sample analysis",
        "skill_score": result["score"],
        "tfidf_score": ai["tfidf_score"], "semantic_score": ai["semantic_score"],
        "matched_skills": result["matched"], "missing_skills": result["missing"],
        "result": result, "ai_result": ai
    }
    pdf = generate_pdf_report(record, recommend_projects(result["missing"]),
                              generate_roadmap(result["missing"]))
    return send_file(pdf, mimetype="application/pdf", as_attachment=True,
                     download_name="SkillBridge_Demo_Report.pdf")


# ERROR HANDLERS

@app.errorhandler(CSRFError)
def csrf_error(error):
    app.logger.warning("CSRF rejected %s %s: %s", request.method, request.path, error.description)
    return "Invalid or expired request. Refresh the page and try again.", 400


@app.errorhandler(400)
def bad_request(error):

    return (
        "Invalid or expired request. "
        "Refresh the page and try again.",
        400
    )


@app.errorhandler(404)
def page_not_found(error):

    return (
        "The requested page or analysis was not found.",
        404
    )


@app.errorhandler(413)
def file_too_large(error):

    return (
        "Upload request is too large. "
        "Please select a PDF smaller than 5 MB.",
        413
    )


@app.errorhandler(429)
def too_many_requests(error):

    return (
        "Too many requests. "
        "Please wait and try again.",
        429
    )


@app.errorhandler(500)
def internal_error(error):

    return (
        "An unexpected server error occurred. "
        "Please try again later.",
        500
    )


# RUN APPLICATION

if __name__ == "__main__":

    debug_mode = (
        os.getenv("FLASK_DEBUG", "0") == "1"
    )

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=debug_mode

    )
