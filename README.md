
# SkillBridge AI

### Smart Resume and Job Description Gap Analyzer

![Python](https://img.shields.io/badge/Python-3.11-blue) ![Flask](https://img.shields.io/badge/Backend-Flask-lightgrey) ![ONNX](https://img.shields.io/badge/Inference-ONNX_Runtime-blue) ![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue)

**Deployment status:** Local application with cloud database support; public Render deployment and resource testing pending. No live URL is available yet.

SkillBridge AI is an AI-powered career development platform
that analyzes resumes, compares them with job descriptions,
identifies skill gaps, and provides personalized recommendations
to help candidates prepare for their target job roles.

The application combines Natural Language Processing,
semantic similarity, rule-based skill extraction, and
full-stack web development to provide actionable career insights.

---

## Problem Statement

Students and job seekers often struggle to understand the
difference between their existing skills and the technical
requirements of their desired job roles.

Traditional resume screening tools may provide matching scores
without explaining how candidates can improve their profiles.

SkillBridge AI addresses this problem by providing skill gap
analysis, portfolio project recommendations, structured learning
roadmaps, and personalized interview preparation.

---

## Objectives

- Extract readable text from PDF resumes.
- Identify technical skills from resumes and job descriptions.
- Calculate skill coverage and contextual similarity.
- Identify matching, missing, and additional skills.
- Recommend practical portfolio projects.
- Generate personalized learning roadmaps.
- Provide technical interview questions and answers.
- Track interview preparation progress.
- Generate downloadable PDF analysis reports.

---

## Key Features

### 1. Resume Analyzer

- PDF resume upload.
- Automatic text extraction using PyMuPDF.
- Job description and target role input.
- PDF and input validation.

### 2. Skill Gap Analysis

- Rule-based skill extraction.
- Regular expression matching.
- Skill alias normalization.
- Matching and missing skill identification.
- Skill coverage percentage calculation.

### 3. AI Insights

- TF-IDF vectorization.
- Cosine similarity.
- Quantized MiniLM embeddings via ONNX Runtime.
- all-MiniLM-L6-v2 pretrained model.
- Contextual similarity analysis.

### 4. Portfolio Recommendations

- Skill-based project recommendations.
- Project descriptions.
- Difficulty levels.
- Estimated project duration.
- Recommended technologies.

### 5. Personalized Learning Roadmap

- Structured daily learning plans.
- Skill-specific learning resources.
- Practical implementation tasks.

### 6. Interview Preparation

- Technical interview questions.
- Coding questions and sample answers.
- Skill and difficulty filters.
- Priority questions based on skill gaps.
- Persistent preparation progress.

### 7. Analysis History

- SQLite for local development and Neon PostgreSQL for cloud storage.
- Per-account analysis history and authorization.
- Previous analysis retrieval.
- Historical skill coverage statistics.
- Saved dashboard access.
- Analysis deletion.

### 8. PDF Report Generation

- Downloadable career analysis reports.
- Skill coverage and similarity scores.
- Matching and missing skills.
- Project recommendations.
- Personalized learning plans.

### 9. Accounts and Guest Demo

- Registration, login and logout with Flask-Login.
- Password hashing and account-specific analysis history.
- Read-only fictional guest demo with precomputed scores and sample PDF report.
- Guest practice progress is not permanently saved.

### 10. Security and Performance

- PDF header and file size validation.
- PDF page and extracted text limits.
- Input validation.
- Browser security headers.
- Parameterized SQL queries and ownership checks.
- CSRF protection and application-level rate limiting.
- Environment-based secrets and configurable secure cookies.
- AI model caching.
- Post/Redirect/Get design pattern.
- Debug mode disabled by default.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Database | SQLite, Neon PostgreSQL, psycopg |
| Natural Language Processing | TF-IDF, Regular Expressions |
| Machine Learning | Scikit-learn |
| Semantic Analysis | Quantized all-MiniLM-L6-v2, ONNX Runtime, Tokenizers |
| Authentication | Flask-Login, Werkzeug password hashing |
| Security | Flask-WTF, Flask-Limiter |
| Deployment | Gunicorn, Docker configuration, Render (planned) |
| Mathematical Processing | NumPy |
| PDF Extraction | PyMuPDF |
| PDF Generation | ReportLab |
| Data Visualization | Matplotlib |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

---

## System Architecture

```mermaid
flowchart TD
    A[Visitor] --> B{Account or guest}
    B -->|Guest| C[Precomputed fictional demo]
    B -->|Account| D[Flask authentication]
    D --> E[Validated PDF and job description]
    E --> F[PyMuPDF text extraction]
    F --> G[Skill gap analysis]
    F --> H[TF-IDF and ONNX MiniLM]
    G --> I[Recommendations and interview questions]
    G --> J[User-scoped analysis storage]
    H --> J
    J --> K{Database backend}
    K --> L[SQLite]
    K --> M[Neon PostgreSQL]
    J --> N[Career dashboard]
    I --> N
    C --> N
    N --> O[PDF report]
```

---

## Application Workflow

1. The user registers or signs in, then enters a target job role.
2. The user uploads a PDF resume.
3. The user provides a job description.
4. The application validates the uploaded document.
5. Resume text is extracted using PyMuPDF.
6. Skills are extracted from the resume and job description.
7. Matching and missing skills are identified.
8. TF-IDF and semantic similarity scores are calculated.
9. Project recommendations and learning roadmaps are generated.
10. Technical interview questions are prepared.
11. Analysis results are stored under the user account in the configured database.
12. The user views the dashboard and downloads a PDF report.

Guests can instead explore a precomputed fictional example without registering.

---

## Algorithms and Techniques

### Skill Extraction

Regular expressions and a predefined skill dictionary are used
to identify technical skills. Skill aliases are normalized to
improve consistency.

### Skill Coverage

Skill Coverage (%) =

(Number of Matching Skills / Number of Required Skills) x 100

This score represents detected skill coverage and does not
measure hiring probability.

### TF-IDF

Term Frequency-Inverse Document Frequency converts text into
numerical feature vectors based on word and phrase importance.

### Cosine Similarity

Cosine similarity measures the similarity between numerical
text representations.

### Quantized MiniLM and ONNX Runtime

The pretrained all-MiniLM-L6-v2 model is executed using a quantized ONNX model on CPU. Text is split into chunks, tokenized, pooled using the attention mask and normalized. The semantic score averages the best resume-chunk cosine match for each job-description chunk. Quantization reduces model size; score differences and hosting memory usage require validation. If semantic inference fails, the application can still return TF-IDF results.

### Recommendation Engine

A rule-based recommendation engine maps detected skill gaps
to relevant portfolio projects, learning resources, and
interview questions.

---

## Project Structure

```text
SkillBridge-AI/
|
|-- app.py
|-- auth.py
|-- db_connection.py
|-- demo.py
|-- demo_data.json
|-- wsgi.py
|-- Dockerfile
|-- .dockerignore
|-- .env.example
|-- database.py
|-- resume_parser.py
|-- skill_analyzer.py
|-- ai_analyzer.py
|-- recommendations.py
|-- roadmap.py
|-- interview.py
|-- report_generator.py
|-- evaluation.py
|-- security.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- templates/
|   |-- index.html
|   |-- login.html
|   |-- register.html
|
|-- static/
|   |-- style.css
|   |-- auth.css
|   |-- script.js
|
|-- evaluation_results/
|   |-- test_results.csv
|   |-- evaluation_summary.txt
|   |-- performance_metrics.png
|   |-- confusion_matrix.png
|
|-- screenshots/
```

Database tables are initialized when the application starts. SQLite remains the default local backend. Private database files, credentials and virtual environments must remain outside version control.

---

## Installation and Setup

### Prerequisites

- Python 3.11 recommended, with compatible dependencies
- Git
- Visual Studio Code or another code editor

### Step 1: Download the Repository

Download or clone this GitHub repository and open the
SkillBridge-AI project folder.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure the Environment

Copy `.env.example` to `.env` and configure the following values locally:

```dotenv
SECRET_KEY=replace_with_a_generated_secret
FLASK_DEBUG=0
DB_BACKEND=sqlite
DATABASE_URL=
COOKIE_SECURE=0
```

Generate a random secret with `python -c "import secrets; print(secrets.token_hex(32))"` and replace the placeholder privately. Never commit `.env`.

For Neon, set `DB_BACKEND=postgresql` and supply your private PostgreSQL connection URL in `DATABASE_URL`. Local accounts are not automatically migrated. Log out before switching databases; use separate secret keys for separate environments.

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open the Application

Open the following address in your browser:

http://127.0.0.1:5000

The pretrained semantic similarity model may require an
internet connection during its initial download.

No paid AI API is required.

## Cloud Deployment (Planned)

Render native Python deployment is the proposed hosting route. Use the repository root, install dependencies with `pip install -r requirements.txt`, and start with:

```bash
gunicorn --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 180 wsgi:app
```

Set `SECRET_KEY` (a separate production secret), `DB_BACKEND=postgresql`, `DATABASE_URL`, `FLASK_DEBUG=0` and `COOKIE_SECURE=1` in the hosting provider's secret environment settings. The Dockerfile is an alternative container configuration. Do not expose personal resume uploads until authorization, CSRF, rate limiting behind the hosting proxy, dependency and resource tests are complete. Free hosting availability and 512 MB compatibility are not guaranteed.

## Live Demo

[Launch SkillBridge AI](https://skillbridge-ai-85ll.onrender.com)

Explore the application using Guest Demo
without creating an account.

Hosted on Render's free tier. The first
request after inactivity may take
50 seconds or more.
---

## NLP Evaluation

The skill extraction module is evaluated using 20 manually
labelled synthetic test cases.

The following evaluation metrics are calculated:

- Accuracy
- Precision
- Recall
- F1-score
- Exact match accuracy
- Average execution time
- Confusion matrix

To run the evaluation:

```bash
python evaluation.py
```

### Evaluation Results

The measured evaluation results are available in:

[evaluation_summary.txt](evaluation_results/evaluation_summary.txt)

### Performance Metrics

![Performance Metrics](evaluation_results/performance_metrics.png)

### Confusion Matrix

![Confusion Matrix](evaluation_results/confusion_matrix.png)

This preliminary evaluation measures rule-based skill
extraction on a small synthetic dataset. It does not
independently validate the semantic similarity model
or predict recruitment outcomes.

---

## Database Design

The application supports SQLite and PostgreSQL to store user accounts, derived analysis results and interview preparation progress.

### Users Table

- User ID
- Name and unique email
- Password hash
- Account creation timestamp

### Analyses Table

- Analysis ID
- Owner user ID (foreign key)
- Target job role
- Skill coverage score
- TF-IDF similarity score
- Semantic similarity score
- Matching skills
- Missing skills
- Analysis timestamp
- Complete skill analysis JSON
- Complete AI analysis JSON

### Interview Progress Table

- Analysis ID
- Question ID
- Practice completion status

Users have many analyses; analyses have many interview progress entries. Ownership checks scope analysis retrieval, deletion, report downloads and progress updates to the authenticated account.

---

## Application Screenshots

These screenshots document the original dashboard; newer authentication and ONNX features may not be reflected.

### Resume Analyzer

![Resume Analyzer](screenshots/resume-analyzer.png)

### Career Dashboard

![Career Dashboard](screenshots/dashboard.png)

### Skill Gap Analysis

![Skill Gap Analysis](screenshots/skill-gap.png)

### AI Insights

![AI Insights](screenshots/ai-insights.png)

### Portfolio Recommendations

![Portfolio Projects](screenshots/projects.png)

### Learning Roadmap

![Learning Roadmap](screenshots/roadmap.png)

### Interview Preparation

![Interview Preparation](screenshots/interview.png)

### Analysis History

![Analysis History](screenshots/history.png)

---

## Privacy and Limitations

- Original resume text and job descriptions are not
  permanently stored in the database.
- The current skill extraction method depends on a
  predefined skill dictionary.
- Keyword matching may produce false positives.
- Scanned image-only PDFs are not supported.
- Semantic similarity does not predict hiring probability.
- Recommendations are rule-based rather than generated
  by a large language model.
- Account information and derived results are stored; use fictional resumes for testing.
- Authentication, per-user authorization, CSRF protection and rate limiting are implemented, but production security verification remains pending.
- In-memory rate limits are not shared across processes or restarts.
- Quantized inference may differ from the original model; the synthetic skill extraction evaluation does not validate it.
- Public hosting performance and memory consumption remain unverified.

---

## Future Enhancements

- Account recovery, email verification and account deletion workflows.
- Context-aware skill extraction.
- Resume improvement suggestions.
- Resume formatting analysis.
- OCR support for scanned resumes.
- Larger independent evaluation datasets.
- Job role recommendation system.
- Adaptive interview preparation.
- Validated cloud deployment, monitoring and stronger abuse prevention.

---

## Learning Outcomes

This project demonstrates practical knowledge of:

- Full-stack web development.
- Natural Language Processing.
- Pretrained machine learning models.
- Semantic text similarity.
- Database design and integration.
- PDF processing and report generation.
- Software evaluation and testing.
- Web application security.
- Version control and technical documentation.

---

## Developer

Abinaya M

B.Tech Computer Science and Engineering

SRM Institute of Science and Technology, Ramapuram

---

## Conclusion

SkillBridge AI bridges the gap between a candidate's
existing skills and the requirements of a target job role.

By combining resume analysis, contextual similarity,
skill-based recommendations, and interview preparation,
the platform provides a structured approach to career
development and placement readiness.
