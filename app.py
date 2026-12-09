
import os
import hashlib

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    send_file,
    abort,
    jsonify
)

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

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = (

    MAX_FILE_SIZE + 256 * 1024

)


# INITIALIZE DATABASE

init_db()

init_practice_db()


# SECURITY HEADERS

@app.after_request
def secure_response(response):

    return add_security_headers(response)


# GENERATE QUESTION IDS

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


# RESTORE SKILL ANALYSIS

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


# RESTORE AI ANALYSIS

def restore_ai_result(record):

    if record.get("ai_result") is not None:

        return record["ai_result"]

    return {

        "tfidf_score": record["tfidf_score"],

        "semantic_score": record["semantic_score"],

        "summary": (

            "This analysis was saved before "
            "complete AI summaries were stored. "
            "The original similarity scores "
            "are displayed."

        ),

        "semantic_error": None

    }


# MAIN WEBSITE

@app.route("/", methods=["GET", "POST"])
def home():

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


    # ANALYZE NEW RESUME

    if request.method == "POST":

        resume = request.files.get("resume")

        jd = request.form.get(
            "jd", ""
        ).strip()

        job_role = request.form.get(
            "job_role", ""
        ).strip()


        # VALIDATE INPUTS

        error = validate_inputs(

            resume,

            job_role,

            jd

        )


        # PROCESS VALID RESUME

        if error is None:

            try:

                resume_text = extract_text(resume)

            except ValueError as exception:

                error = str(exception)


        # PERFORM ANALYSIS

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


    # REOPEN SAVED ANALYSIS

    elif request.args.get("analysis_id") is not None:

        analysis_id = request.args.get(

            "analysis_id",

            type=int

        )

        if analysis_id is None:

            abort(400)

        record = get_analysis(analysis_id)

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

            analysis_id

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

        if requested_page in allowed_pages:

            initial_page = requested_page

        else:

            initial_page = "dashboard"


    # OPEN HISTORY

    elif request.args.get("page") == "history":

        initial_page = "history"


    # LOAD HISTORY

    history = get_history()

    statistics = get_statistics()


    # DISPLAY WEBSITE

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

        analysis_id=analysis_id

    )


# SAVE INTERVIEW PROGRESS

@app.route("/save-progress", methods=["POST"])
def save_progress():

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

    record = get_analysis(analysis_id)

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

    save_practice_progress(

        analysis_id,

        question_id,

        practiced

    )

    return jsonify({

        "success": True,

        "message": "Progress saved"

    })


# DELETE ANALYSIS

@app.route(

    "/delete-analysis/<int:analysis_id>",

    methods=["POST"]

)
def remove_analysis(analysis_id):

    if get_analysis(analysis_id) is None:

        abort(404)

    delete_analysis(analysis_id)

    return redirect(

        url_for("home", page="history"),

        code=303

    )


# DOWNLOAD PDF REPORT

@app.route("/download-report/<int:analysis_id>")
def download_report(analysis_id):

    record = get_analysis(analysis_id)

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


# ERROR HANDLING

@app.errorhandler(400)
def bad_request(error):

    return (

        "Invalid request. "
        "Please return to the home page.",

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
