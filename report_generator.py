
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.styles import ParagraphStyle

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def format_score(value):

    if value is None:
        return "N/A"

    return f"{value:.2f}%"


def generate_pdf_report(record, projects, roadmaps):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=45,
        title="SkillBridge AI - Career Analysis Report"
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="ReportTitle",
        fontName="Helvetica-Bold",
        fontSize=27,
        leading=34,
        textColor=colors.HexColor("#4338CA"),
        spaceAfter=12
    ))

    styles.add(ParagraphStyle(
        name="SectionTitle",
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=20,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=16,
        spaceAfter=10
    ))

    styles.add(ParagraphStyle(
        name="ReportBody",
        fontSize=10,
        leading=16,
        textColor=colors.HexColor("#334155"),
        spaceAfter=8
    ))

    elements = []

    def body(text):

        elements.append(
            Paragraph(
                escape(str(text)),
                styles["ReportBody"]
            )
        )

    def heading(text):

        elements.append(
            Paragraph(
                escape(str(text)),
                styles["SectionTitle"]
            )
        )


    # REPORT HEADER

    elements.append(
        Paragraph(
            "SkillBridge AI",
            styles["ReportTitle"]
        )
    )

    body("Personalized Career Analysis Report")

    body("Target Job Role: " + record["job_role"])

    body("Analysis Date: " + record["created_at"])

    elements.append(Spacer(1, 12))


    # ANALYSIS SCORES

    heading("01. Analysis Overview")

    score_data = [

        [
            "Skill Match",
            "TF-IDF Similarity",
            "Semantic Similarity"
        ],

        [
            format_score(record["skill_score"]),
            format_score(record["tfidf_score"]),
            format_score(record["semantic_score"])
        ]

    ]

    score_table = Table(
        score_data,
        colWidths=[170, 170, 170]
    )

    score_table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#4338CA")),

        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),

        ("BACKGROUND", (0, 1), (-1, 1),
         colors.HexColor("#EEF2FF")),

        ("TEXTCOLOR", (0, 1), (-1, 1),
         colors.HexColor("#4338CA")),

        ("FONTNAME", (0, 0), (-1, -1),
         "Helvetica-Bold"),

        ("FONTSIZE", (0, 0), (-1, 0), 10),

        ("FONTSIZE", (0, 1), (-1, 1), 19),

        ("ALIGN", (0, 0), (-1, -1), "CENTER"),

        ("TOPPADDING", (0, 0), (-1, -1), 15),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 15),

        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.white)

    ]))

    elements.append(score_table)

    elements.append(Spacer(1, 12))


    # SKILL GAP ANALYSIS

    heading("02. Skill Gap Analysis")

    matched = record["matched_skills"]

    missing = record["missing_skills"]

    body(f"Matching Skills: {len(matched)}")

    body(", ".join(matched) if matched
         else "None detected.")

    body(f"Missing Skills: {len(missing)}")

    body(", ".join(missing) if missing
         else "None detected.")

    body(
        "Missing skills represent job-related keywords "
        "that were not detected in the resume. "
        "They do not necessarily indicate a lack of ability."
    )


    # PROJECT RECOMMENDATIONS

    heading("03. Recommended Portfolio Projects")

    if projects:

        for index, project in enumerate(projects, 1):

            body(
                f"{index}. {project['title']}"
            )

            body(
                f"Target Skill: {project['skill']}"
            )

            body(project["description"])

            body(
                f"Difficulty: {project['difficulty']} | "
                f"Duration: {project['duration']}"
            )

            technologies = project.get(
                "technologies", []
            )

            if isinstance(technologies, str):
                technology_text = technologies
            else:
                technology_text = ", ".join(technologies)

            body("Technologies: " + technology_text)

            elements.append(Spacer(1, 8))

    else:

        body("No project recommendations available.")


    # LEARNING ROADMAP

    heading("04. Personalized Learning Roadmap")

    if roadmaps:

        for roadmap in roadmaps:

            heading(
                roadmap["skill"].upper()
                + " Learning Plan"
            )

            for day in roadmap["days"]:

                body(
                    f"Day {day['day']}: "
                    f"{day['task']}"
                )

            body(
                "Learning Resource: "
                + roadmap["resource"]
            )

            if roadmap.get("url"):

                body(roadmap["url"])

    else:

        body("No learning roadmap available.")


    # FINAL RECOMMENDATIONS

    heading("05. Career Preparation Recommendations")

    body(
        "Focus on relevant missing skills, "
        "complete practical portfolio projects "
        "and prepare for technical interviews."
    )

    body(
        "Update your resume with genuine project "
        "experience and demonstrated skills."
    )

    body(
        "These scores measure detected skill coverage "
        "and text similarity. They do not predict "
        "hiring probability."
    )


    # PAGE FOOTER

    def footer(canvas, doc):

        canvas.saveState()

        canvas.setStrokeColor(
            colors.HexColor("#E2E8F0")
        )

        canvas.line(40, 38, 555, 38)

        canvas.setFont("Helvetica", 8)

        canvas.setFillColor(
            colors.HexColor("#64748B")
        )

        canvas.drawString(
            40,
            25,
            "SkillBridge AI | Career Intelligence Platform"
        )

        canvas.drawRightString(
            555,
            25,
            f"Page {doc.page}"
        )

        canvas.restoreState()


    document.build(
        elements,
        onFirstPage=footer,
        onLaterPages=footer
    )

    buffer.seek(0)

    return buffer
