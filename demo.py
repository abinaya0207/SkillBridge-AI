
# SKILLBRIDGE AI - GUEST DEMO DATA

DEMO_JOB_ROLE = "Junior Full Stack Developer"


# FICTIONAL SAMPLE RESUME

DEMO_RESUME = """
Alex Morgan

Professional Summary

Computer Science graduate with knowledge
of software development and database management.

Technical Skills

Python, Java, HTML, CSS, JavaScript,
SQL, MySQL, Flask, Git, GitHub,
Data Structures, Algorithms, OOP, DBMS.

Projects

Student Management System

Developed a Python and MySQL application
for managing student records.

Personal Portfolio Website

Created a responsive website using
HTML, CSS and JavaScript.

Skills

Communication, Problem Solving,
Teamwork and Analytical Thinking.
"""


# SAMPLE JOB DESCRIPTION

DEMO_JOB_DESCRIPTION = """
We are looking for a Junior Full Stack Developer.

Required Skills:

Python, Java, HTML, CSS, JavaScript,
React, Node.js, Flask, REST API,
SQL, MySQL, MongoDB, Git, GitHub,
Docker, AWS, Linux, Data Structures,
Algorithms, OOP, DBMS,
Communication and Problem Solving.

The candidate should have experience
in building web applications,
working with databases and developing
scalable software solutions.
"""


# GENERATE SAMPLE SKILL ANALYSIS

def get_demo_result():

    from skill_analyzer import analyze_gap

    return analyze_gap(
        DEMO_RESUME,
        DEMO_JOB_DESCRIPTION
    )


# GENERATE AND STORE DEMO AI RESULTS

def generate_demo_data():

    import json

    from pathlib import Path
    from ai_analyzer import analyze_ai

    result = get_demo_result()

    ai_result = analyze_ai(
        DEMO_RESUME,
        DEMO_JOB_DESCRIPTION
    )

    if ai_result.get("semantic_score") is None:

        raise RuntimeError(
            "Semantic analysis failed. "
            "Check the AI model and try again."
        )

    demo_data = {

        "job_role": DEMO_JOB_ROLE,

        "result": result,

        "ai_result": ai_result

    }

    file_path = (
        Path(__file__).parent / "demo_data.json"
    )

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            demo_data,
            file,
            indent=4
        )

    print("Guest demo data generated successfully.")

    print("Skill Match:", result["score"])

    print("TF-IDF Score:", ai_result["tfidf_score"])

    print("Semantic Score:", ai_result["semantic_score"])


# LOAD PRECOMPUTED DEMO DATA

def load_demo_data():

    import json

    from pathlib import Path

    file_path = (
        Path(__file__).parent / "demo_data.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:

        return json.load(file)


# RUN DEMO GENERATION

if __name__ == "__main__":

    generate_demo_data()
