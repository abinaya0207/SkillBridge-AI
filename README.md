
# SkillBridge AI

### Smart Resume and Job Description Gap Analyzer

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
- Sentence Transformer embeddings.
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

- SQLite database integration.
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

### 9. Security and Performance

- PDF header and file size validation.
- PDF page and extracted text limits.
- Input validation.
- Browser security headers.
- Parameterized SQL queries.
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
| Database | SQLite |
| Natural Language Processing | TF-IDF, Regular Expressions |
| Machine Learning | Scikit-learn |
| Semantic Analysis | Sentence Transformers, MiniLM |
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
    A[User] --> B[Web Interface]
    B --> C[Flask Backend]
    C --> D[Input Validation]
    D --> E[PDF Text Extraction]
    E --> F[Skill Extraction]
    F --> G[Skill Gap Analysis]
    E --> H[TF-IDF Analysis]
    E --> I[MiniLM Semantic Analysis]
    G --> J[Project Recommendations]
    G --> K[Learning Roadmap]
    G --> L[Interview Preparation]
    G --> M[SQLite Database]
    H --> M
    I --> M
    L --> M
    M --> N[Career Dashboard]
    J --> N
    K --> N
    L --> N
    N --> O[PDF Report Generation]
```

---

## Application Workflow

1. The user enters a target job role.
2. The user uploads a PDF resume.
3. The user provides a job description.
4. The application validates the uploaded document.
5. Resume text is extracted using PyMuPDF.
6. Skills are extracted from the resume and job description.
7. Matching and missing skills are identified.
8. TF-IDF and semantic similarity scores are calculated.
9. Project recommendations and learning roadmaps are generated.
10. Technical interview questions are prepared.
11. Analysis results are stored in SQLite.
12. The user views the dashboard and downloads a PDF report.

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

### Sentence Transformers

The pretrained all-MiniLM-L6-v2 model generates contextual
text embeddings for semantic similarity analysis.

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
|
|-- static/
|   |-- style.css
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

The SQLite database is created automatically when the
application starts. Private database files and virtual
environments are excluded from version control.

---

## Installation and Setup

### Prerequisites

- Python 3.10 or later, with compatible dependencies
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

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open the Application

Open the following address in your browser:

http://127.0.0.1:5000

The pretrained semantic similarity model may require an
internet connection during its initial download.

No paid AI API is required.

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

The application uses SQLite to store analysis results
and interview preparation progress.

### Analyses Table

- Analysis ID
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

The tables are connected using a foreign key relationship.

---

## Application Screenshots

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
- The current application is designed for local,
  single-user operation.
- Authentication, per-user authorization, CSRF protection,
  rate limiting, and production security are required
  before public multi-user deployment.

---

## Future Enhancements

- User authentication and individual accounts.
- Context-aware skill extraction.
- Resume improvement suggestions.
- Resume formatting analysis.
- OCR support for scanned resumes.
- Larger independent evaluation datasets.
- Job role recommendation system.
- Adaptive interview preparation.
- Cloud deployment with appropriate security controls.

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
