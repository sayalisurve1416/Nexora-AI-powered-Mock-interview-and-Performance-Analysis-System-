
import os
from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session
)
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from db import get_db_connection

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "development-only-key")


@app.route("/")
def home():
    
 if session.get("user_id"):
    return render_template("dashboard.html")
 return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Please fill in all fields.", "error")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must be at least 8 characters.", "error")
            return render_template("register.html")

        connection = None
        cursor = None

        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT id FROM users WHERE email = %s",
                (email,)
            )

            if cursor.fetchone():
                flash("This email is already registered. Please log in.", "error")
                return render_template("register.html")

            password_hash = generate_password_hash(password)

            cursor.execute(
                """INSERT INTO users (name, email, password_hash)
                   VALUES (%s, %s, %s)""",
                (name, email, password_hash)
            )
            connection.commit()

            flash("Account created successfully! Please log in.", "success")
            return redirect(url_for("login"))

        except Exception:
            app.logger.exception("Registration failed")
            flash("Something went wrong. Please try again.", "error")

        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None and connection.is_connected():
                connection.close()

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        connection = None
        cursor = None

        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                "SELECT id, name, email, password_hash FROM users WHERE email = %s",
                (email,)
            )
            user = cursor.fetchone()

            if user and check_password_hash(user["password_hash"], password):
                session.clear()
                session["user_id"] = user["id"]
                session["user_name"] = user["name"]
                return redirect(url_for("dashboard"))

            flash("Invalid email or password.", "error")

        except Exception:
            app.logger.exception("Login failed")
            flash("Unable to log in right now. Please try again.", "error")

        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None and connection.is_connected():
                connection.close()

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if not session.get("user_id"):
        flash("Please log in to continue.", "error")
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        name=session.get("user_name", "Student")
    )


@app.route("/logout")
def logout():
    session.clear()
    flash("You have logged out successfully.", "success")
    return redirect(url_for("login"))


@app.route("/questions")
def question_bank():
    if not session.get("user_id"):
        flash("Please log in to continue.", "error")
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, question_text, topic, company, difficulty,
               question_type, answer, explanation
        FROM questions
        ORDER BY id DESC
    """)
    questions = cursor.fetchall()

    cursor.execute("SELECT DISTINCT topic FROM questions ORDER BY topic")
    topics = [row["topic"] for row in cursor.fetchall()]

    cursor.execute("SELECT DISTINCT company FROM questions ORDER BY company")
    companies = [row["company"] for row in cursor.fetchall()]

    cursor.close()
    conn.close()

    return render_template(
        "questions.html",
        questions=questions,
        topics=topics,
        companies=companies,
        search="",
        selected_topic="",
        selected_company="",
        selected_difficulty=""
    )


@app.route("/admin/questions/add", methods=["GET", "POST"])
def add_question():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    if request.method == "POST":
        question_text = request.form.get("question_text", "").strip()
        topic = request.form.get("topic", "").strip()
        company = request.form.get("company", "").strip() or "General"
        difficulty = request.form.get("difficulty", "Easy")
        question_type = request.form.get("question_type", "Technical")
        answer = request.form.get("answer", "").strip()
        explanation = request.form.get("explanation", "").strip()

        if not question_text or not topic or not answer:
            flash("Please fill in the question, topic and answer.", "error")
            return render_template("question_form.html", question=None)

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO questions
            (question_text, topic, company, difficulty,
             question_type, answer, explanation)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            question_text, topic, company, difficulty,
            question_type, answer, explanation
        ))

        conn.commit()
        cursor.close()
        conn.close()

        flash("Question added successfully!", "success")
        return redirect(url_for("admin_questions"))

    return render_template("question_form.html", question=None)

@app.route("/admin/questions/edit/<int:question_id>", methods=["GET", "POST"])
def edit_question(question_id):
    if not session.get("user_id"):
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        question_text = request.form.get("question_text", "").strip()
        topic = request.form.get("topic", "").strip()
        company = request.form.get("company", "").strip() or "General"
        difficulty = request.form.get("difficulty", "Easy")
        question_type = request.form.get("question_type", "Technical")
        answer = request.form.get("answer", "").strip()
        explanation = request.form.get("explanation", "").strip()

        if not question_text or not topic or not answer:
            cursor.close()
            conn.close()
            flash("Please fill in the question, topic and answer.", "error")
            return redirect(url_for("edit_question", question_id=question_id))

        cursor.execute("""
            UPDATE questions
            SET question_text=%s, topic=%s, company=%s,
                difficulty=%s, question_type=%s,
                answer=%s, explanation=%s
            WHERE id=%s
        """, (
            question_text, topic, company, difficulty,
            question_type, answer, explanation, question_id
        ))

        conn.commit()
        cursor.close()
        conn.close()

        flash("Question updated successfully!", "success")
        return redirect(url_for("admin_questions"))

    cursor.execute("SELECT * FROM questions WHERE id=%s", (question_id,))
    question = cursor.fetchone()

    cursor.close()
    conn.close()

    if question is None:
        flash("Question not found.", "error")
        return redirect(url_for("admin_questions"))

    return render_template("question_form.html", question=question)

@app.route("/admin/questions")

def admin_questions():
    if not session.get("user_id"):
        flash("Please log in to continue.", "error")
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT id, question_text, topic, company, difficulty, question_type
        FROM questions
        ORDER BY id DESC
    """)
    questions = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template("admin_questions.html", questions=questions)

@app.route("/admin/questions/delete/<int:question_id>", methods=["POST"])
def delete_question(question_id):
    if not session.get("user_id"):
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM questions WHERE id = %s",
        (question_id,)
    )

    conn.commit()
    cursor.close()
    conn.close()

    flash("Question deleted successfully.", "success")
    return redirect(url_for("admin_questions"))



@app.route("/mock-interview", methods=["GET", "POST"])
def mock_interview():
    if not session.get("user_id"):
        flash("Please log in to continue.", "error")
        return redirect(url_for("login"))

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Submit answers
        if request.method == "POST":
            question_ids = []

            for qid in request.form.getlist("question_ids"):
                try:
                    question_ids.append(int(qid))
                except ValueError:
                    continue

            # Remove duplicate question IDs
            question_ids = list(dict.fromkeys(question_ids))

            if not question_ids:
                flash("No questions received. Please try again.", "error")
                return redirect(url_for("mock_interview"))

            # Create interview record
            cursor.execute("""
                INSERT INTO mock_interviews
                (user_id, category, total_questions, score,
                 status, started_at, completed_at)
                VALUES (%s, %s, %s, %s, %s, NOW(), NOW())
            """, (
                session["user_id"],
                "Mixed",
                len(question_ids),
                0,
                "Completed"
            ))

            interview_id = cursor.lastrowid

            # Save each answer
            for question_id in question_ids:
                answer = request.form.get(
                    f"answer_{question_id}", ""
                ).strip()

                cursor.execute("""
                    INSERT INTO mock_interview_answers
                    (interview_id, question_id, user_answer)
                    VALUES (%s, %s, %s)
                """, (
                    interview_id,
                    question_id,
                    answer
                ))

            conn.commit()

            flash("Your answers have been submitted successfully!", "success")
            return redirect(url_for("mock_interview_result", interview_id=interview_id)) 

        # Display random questions
        cursor.execute("""
            SELECT id, question_text, topic, company,
                   difficulty, question_type
            FROM questions
            ORDER BY RAND()
            LIMIT 5
        """)

        questions = cursor.fetchall()

        return render_template(
            "mock_interview.html",
            questions=questions
        )

    except Exception:
        if conn:
            conn.rollback()

        app.logger.exception("Mock interview submission failed")
        flash("Could not submit answers. Please check the terminal.", "error")
        return redirect(url_for("mock_interview"))

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()



@app.route("/aptitude-practice", methods=["GET", "POST"])
def aptitude_practice():
    if not session.get("user_id"):
        flash("Please log in to continue.", "error")
        return redirect(url_for("login"))

    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        if request.method == "POST":
            cursor.execute("""
                SELECT id, correct_option
                FROM questions
                WHERE question_type = 'Aptitude'
                  AND option_a IS NOT NULL
                  AND option_b IS NOT NULL
                  AND option_c IS NOT NULL
                  AND option_d IS NOT NULL
                  AND correct_option IS NOT NULL
            """)
            correct_answers = {
                str(row["id"]): row["correct_option"]
                for row in cursor.fetchall()
            }

            score = 0
            total = len(correct_answers)

            for question_id, correct_option in correct_answers.items():
                selected = request.form.get(f"question_{question_id}")
                if selected and selected.upper() == correct_option:
                    score += 1

            cursor.execute("""
                INSERT INTO aptitude_attempts
                    (user_id, total_questions, score)
                VALUES (%s, %s, %s)
            """, (session["user_id"], total, score))
            conn.commit()

            return render_template(
                "aptitude_result.html",
                score=score,
                total=total
            )

        cursor.execute("""
            SELECT id, question_text, topic, difficulty,
                   option_a, option_b, option_c, option_d
            FROM questions
            WHERE question_type = 'Aptitude'
              AND option_a IS NOT NULL
              AND option_b IS NOT NULL
              AND option_c IS NOT NULL
              AND option_d IS NOT NULL
              AND correct_option IS NOT NULL
            ORDER BY id
        """)
        questions = cursor.fetchall()

        return render_template(
            "aptitude_practice.html",
            questions=questions
        )

    except Exception:
        if conn:
            conn.rollback()
        app.logger.exception("Aptitude practice error")
        flash("Unable to load aptitude practice. Please try again.", "error")
        return redirect(url_for("dashboard"))

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(debug=True)
