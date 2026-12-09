
import sqlite3
import json

from pathlib import Path
from datetime import datetime
from contextlib import closing


DB_NAME = Path(__file__).parent / "skillbridge.db"


# DATABASE CONNECTION

def get_connection():

    conn = sqlite3.connect(DB_NAME)

    conn.execute("PRAGMA foreign_keys = ON")

    conn.row_factory = sqlite3.Row

    return conn


# INITIALIZE DATABASE

def init_db():

    with closing(get_connection()) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS analyses (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                job_role TEXT NOT NULL,

                skill_score REAL,

                tfidf_score REAL,

                semantic_score REAL,

                matched_skills TEXT NOT NULL,

                missing_skills TEXT NOT NULL,

                created_at TEXT NOT NULL,

                result_json TEXT,

                ai_json TEXT

            )
        """)


        # UPDATE EXISTING DATABASE

        columns = {

            row["name"]

            for row in conn.execute(
                "PRAGMA table_info(analyses)"
            ).fetchall()

        }


        if "result_json" not in columns:

            conn.execute("""
                ALTER TABLE analyses
                ADD COLUMN result_json TEXT
            """)


        if "ai_json" not in columns:

            conn.execute("""
                ALTER TABLE analyses
                ADD COLUMN ai_json TEXT
            """)


        conn.commit()


# SAVE COMPLETE ANALYSIS

def save_analysis(job_role, result, ai_result):

    ai_result = ai_result or {}

    with closing(get_connection()) as conn:

        cursor = conn.execute("""

            INSERT INTO analyses (

                job_role,

                skill_score,

                tfidf_score,

                semantic_score,

                matched_skills,

                missing_skills,

                created_at,

                result_json,

                ai_json

            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

        """, (

            job_role,

            result.get("score"),

            ai_result.get("tfidf_score"),

            ai_result.get("semantic_score"),

            json.dumps(result.get("matched", [])),

            json.dumps(result.get("missing", [])),

            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            json.dumps(result),

            json.dumps(ai_result)

        ))

        conn.commit()

        return cursor.lastrowid


# CONVERT DATABASE RECORD

def decode_record(row):

    record = dict(row)

    record["matched_skills"] = json.loads(
        record["matched_skills"]
    )

    record["missing_skills"] = json.loads(
        record["missing_skills"]
    )

    record["result"] = (

        json.loads(record["result_json"])

        if record.get("result_json")

        else None

    )

    record["ai_result"] = (

        json.loads(record["ai_json"])

        if record.get("ai_json")

        else None

    )

    return record


# RETRIEVE ANALYSIS HISTORY

def get_history():

    with closing(get_connection()) as conn:

        rows = conn.execute("""

            SELECT * FROM analyses

            ORDER BY id DESC

        """).fetchall()

    return [
        decode_record(row)
        for row in rows
    ]


# RETRIEVE SINGLE ANALYSIS

def get_analysis(analysis_id):

    with closing(get_connection()) as conn:

        row = conn.execute("""

            SELECT * FROM analyses

            WHERE id = ?

        """, (analysis_id,)).fetchone()


    if row is None:

        return None

    return decode_record(row)


# DELETE ANALYSIS

def delete_analysis(analysis_id):

    with closing(get_connection()) as conn:

        conn.execute("""

            DELETE FROM analyses

            WHERE id = ?

        """, (analysis_id,))

        conn.commit()


# HISTORY STATISTICS

def get_statistics():

    with closing(get_connection()) as conn:

        row = conn.execute("""

            SELECT

                COUNT(*) AS total,

                AVG(skill_score) AS average,

                MAX(skill_score) AS best

            FROM analyses

        """).fetchone()


    return {

        "total": row["total"],

        "average": (
            round(row["average"], 2)
            if row["average"] is not None
            else None
        ),

        "best": row["best"]

    }


# INTERVIEW PROGRESS TABLE

def init_practice_db():

    with closing(get_connection()) as conn:

        conn.execute("""

            CREATE TABLE IF NOT EXISTS interview_progress (

                analysis_id INTEGER NOT NULL,

                question_id TEXT NOT NULL,

                practiced INTEGER NOT NULL DEFAULT 0,

                PRIMARY KEY (
                    analysis_id,
                    question_id
                ),

                FOREIGN KEY (analysis_id)

                    REFERENCES analyses(id)

                    ON DELETE CASCADE

            )

        """)

        conn.commit()


# SAVE INTERVIEW PROGRESS

def save_practice_progress(
    analysis_id,
    question_id,
    practiced
):

    with closing(get_connection()) as conn:

        conn.execute("""

            INSERT INTO interview_progress (

                analysis_id,

                question_id,

                practiced

            )

            VALUES (?, ?, ?)

            ON CONFLICT(
                analysis_id,
                question_id
            )

            DO UPDATE SET

                practiced = excluded.practiced

        """, (

            analysis_id,

            question_id,

            int(practiced)

        ))

        conn.commit()


# RETRIEVE INTERVIEW PROGRESS

def get_practice_progress(analysis_id):

    with closing(get_connection()) as conn:

        rows = conn.execute("""

            SELECT question_id

            FROM interview_progress

            WHERE analysis_id = ?

            AND practiced = 1

        """, (analysis_id,)).fetchall()


    return {

        row["question_id"]

        for row in rows

    }


# INITIALIZE DATABASE DIRECTLY

if __name__ == "__main__":

    init_db()

    init_practice_db()

    print("SkillBridge database updated successfully.")
