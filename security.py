
from pathlib import Path


MAX_FILE_SIZE = 5 * 1024 * 1024

MAX_JD_LENGTH = 20000

MAX_ROLE_LENGTH = 100

MAX_PDF_PAGES = 30


# VALIDATE PDF FILE

def validate_pdf(file):

    if file is None or not file.filename:

        return "Please upload a resume."

    extension = Path(file.filename).suffix.lower()

    if extension != ".pdf":

        return "Only PDF files are allowed."

    file.stream.seek(0, 2)

    file_size = file.stream.tell()

    file.stream.seek(0)

    if file_size == 0:

        return "The uploaded file is empty."

    if file_size > MAX_FILE_SIZE:

        return "PDF size must not exceed 5 MB."

    header = file.stream.read(1024)

    file.stream.seek(0)

    if b"%PDF-" not in header:

        return "The uploaded file is not a valid PDF."

    return None


# VALIDATE JOB ROLE

def validate_job_role(job_role):

    if not job_role.strip():

        return "Please enter a target job role."

    if len(job_role) > MAX_ROLE_LENGTH:

        return "Job role must not exceed 100 characters."

    return None


# VALIDATE JOB DESCRIPTION

def validate_job_description(jd):

    if not jd.strip():

        return "Please enter a job description."

    if len(jd.strip()) < 10:

        return "Please enter a more detailed job description."

    if len(jd) > MAX_JD_LENGTH:

        return "Job description must not exceed 20,000 characters."

    return None


# VALIDATE ALL INPUTS

def validate_inputs(resume, job_role, jd):

    return (

        validate_job_role(job_role)

        or validate_pdf(resume)

        or validate_job_description(jd)

    )


# BROWSER SECURITY HEADERS

def add_security_headers(response):

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "DENY"

    response.headers["Referrer-Policy"] = "same-origin"

    response.headers["Permissions-Policy"] = (

        "camera=(), microphone=(), geolocation=()"

    )

    response.headers["Cache-Control"] = "no-store"

    response.headers["Content-Security-Policy"] = (

        "default-src 'self'; "

        "script-src 'self'; "

        "style-src 'self' 'unsafe-inline'; "

        "img-src 'self' data:; "

        "font-src 'self'; "

        "connect-src 'self'; "

        "frame-ancestors 'none'; "

        "object-src 'none'; "

        "base-uri 'self'; "

        "form-action 'self';"

    )

    return response
