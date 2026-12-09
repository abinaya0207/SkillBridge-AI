
import re

SKILLS = [
    "python", "java", "c", "c++", "c#",
    "javascript", "typescript",
    "html", "css", "react", "angular",
    "node.js", "express.js",
    "flask", "django", "fastapi",
    "spring boot",
    "sql", "mysql", "postgresql",
    "mongodb", "sqlite",
    "machine learning", "deep learning",
    "artificial intelligence", "nlp",
    "tensorflow", "pytorch",
    "scikit-learn", "pandas", "numpy",
    "docker", "kubernetes",
    "aws", "azure", "google cloud",
    "git", "github", "linux",
    "rest api",
    "data structures", "algorithms",
    "operating systems", "dbms",
    "computer networks",
    "excel", "power bi", "tableau",
    "firebase", "iot",
    "communication", "problem solving"
]

ALIASES = {
    "react.js": "react",
    "reactjs": "react",
    "nodejs": "node.js",
    "rest apis": "rest api",
    "restful api": "rest api",
    "restful apis": "rest api",
    "natural language processing": "nlp",
    "amazon web services": "aws",
    "problem-solving": "problem solving",
    "object oriented programming": "oop",
    "object-oriented programming": "oop",
    "oop": "oop"
}


def extract_skills(text):

    text = text.lower()
    found_skills = set()

    for alias, skill in ALIASES.items():

        pattern = (
            r"(?<![\w+#])"
            + re.escape(alias)
            + r"(?![\w+#])"
        )

        if re.search(pattern, text):
            found_skills.add(skill)

    for skill in SKILLS:

        pattern = (
            r"(?<![\w+#])"
            + re.escape(skill)
            + r"(?![\w+#])"
        )

        if re.search(pattern, text):
            found_skills.add(skill)

    return found_skills


def analyze_gap(resume_text, jd_text):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(jd_text)

    matched = resume_skills & jd_skills

    missing = jd_skills - resume_skills

    extra = resume_skills - jd_skills

    if len(jd_skills) > 0:

        score = round(
            len(matched) / len(jd_skills) * 100,
            2
        )

    else:
        score = None

    return {
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(jd_skills),
        "matched": sorted(matched),
        "missing": sorted(missing),
        "extra": sorted(extra),
        "score": score,
        "total_required": len(jd_skills),
        "total_matched": len(matched),
        "total_missing": len(missing)
    }
