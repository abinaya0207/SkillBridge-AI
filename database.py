
import sqlite3
import json

from pathlib import Path
from datetime import datetime
from contextlib import closing

from auth import init_auth_db


from db_connection import connect, POSTGRES, ID_COLUMN

def get_connection():
    return connect()


# INITIALIZE DATABASE

def init_db():

    init_auth_db()

    with closing(get_connection()) as conn:

        conn.execute(f"""
            CREATE TABLE IF NOT EXISTS analyses (

                id {ID_COLUMN},

                user_id INTEGER NOT NULL,

                job_role TEXT NOT NULL,

                skill_score REAL,

                tfidf_score REAL,

                semantic_score REAL,

                matched_skills TEXT NOT NULL,

                missing_skills TEXT NOT NULL,

                created_at TEXT NOT NULL,

                result_json TEXT,

                ai_json TEXT,

                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE

            )
        """)

        # UPDATE EXISTING DATABASE

        if not POSTGRES:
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

            if "user_id" not in columns:

                conn.execute("""
                    ALTER TABLE analyses
                    ADD COLUMN user_id INTEGER
                    REFERENCES users(id)
                    ON DELETE CASCADE
                """)

        # IMPROVE DATABASE QUERY PERFORMANCE

        conn.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_analyses_user_id
            ON analyses(user_id)
        """)

        conn.commit()


# SAVE COMPLETE ANALYSIS

def save_analysis(user_id, job_role, result, ai_result):

    if type(user_id) is not int or user_id <= 0:
        raise ValueError("Invalid user ID")

    ai_result = ai_result or {}

    with closing(get_connection()) as conn:

        cursor = conn.execute("""

            INSERT INTO analyses (

                user_id,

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

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

        """ + (" RETURNING id" if POSTGRES else ""), (

            user_id,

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

        analysis_id = cursor.fetchone()["id"] if POSTGRES else cursor.lastrowid
        conn.commit()

        return analysis_id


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


# RETRIEVE USER'S ANALYSIS HISTORY

def get_history(user_id):

    with closing(get_connection()) as conn:

        rows = conn.execute("""

            SELECT * FROM analyses

            WHERE user_id = ?

            ORDER BY id DESC

        """, (user_id,)).fetchall()

    return [
        decode_record(row)
        for row in rows
    ]


# RETRIEVE SINGLE ANALYSIS

def get_analysis(analysis_id, user_id):

    with closing(get_connection()) as conn:

        row = conn.execute("""

            SELECT * FROM analyses

            WHERE id = ?

            AND user_id = ?

        """, (analysis_id, user_id)).fetchone()

    if row is None:

        return None

    return decode_record(row)


# DELETE USER'S ANALYSIS

def delete_analysis(analysis_id, user_id):

    with closing(get_connection()) as conn:

        cursor = conn.execute("""

            DELETE FROM analyses

            WHERE id = ?

            AND user_id = ?

        """, (analysis_id, user_id))

        conn.commit()

        return cursor.rowcount > 0


# USER'S HISTORY STATISTICS

def get_statistics(user_id):

    with closing(get_connection()) as conn:

        row = conn.execute("""

            SELECT

                COUNT(*) AS total,

                AVG(skill_score) AS average,

                MAX(skill_score) AS best

            FROM analyses

            WHERE user_id = ?

        """, (user_id,)).fetchone()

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


# SAVE USER'S INTERVIEW PROGRESS

def save_practice_progress(
    analysis_id,
    question_id,
    practiced,
    user_id
):

    with closing(get_connection()) as conn:

        cursor = conn.execute("""

            INSERT INTO interview_progress (

                analysis_id,

                question_id,

                practiced

            )

            SELECT id, ?, ?

            FROM analyses

            WHERE id = ?

            AND user_id = ?

            ON CONFLICT(
                analysis_id,
                question_id
            )

            DO UPDATE SET

                practiced = excluded.practiced

        """, (

            question_id,

            int(practiced),

            analysis_id,

            user_id

        ))

        conn.commit()

        return cursor.rowcount > 0


# RETRIEVE USER'S INTERVIEW PROGRESS

def get_practice_progress(analysis_id, user_id):

    with closing(get_connection()) as conn:

        rows = conn.execute("""

            SELECT ip.question_id

            FROM interview_progress AS ip

            JOIN analyses AS a

                ON ip.analysis_id = a.id

            WHERE ip.analysis_id = ?

            AND a.user_id = ?

            AND ip.practiced = 1

        """, (analysis_id, user_id)).fetchall()

    return {

        row["question_id"]

        for row in rows

    }


# INITIALIZE DATABASE DIRECTLY

if __name__ == "__main__":

    init_db()

    init_practice_db()

    print("SkillBridge multi-user database updated successfully.")
