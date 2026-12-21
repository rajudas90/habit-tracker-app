import hashlib
import random
import re
import secrets
import smtplib
import sqlite3
from email.message import EmailMessage
from pathlib import Path
import streamlit as st

try:
    import psycopg2
    import psycopg2.extras
    HAS_PSYCOPG2 = True
except ImportError:
    HAS_PSYCOPG2 = False

DB_PATH = Path(__file__).parent / "habits.db"


def get_database_url():
    try:
        return st.secrets.get("DATABASE_URL")
    except Exception:
        return None


def using_postgres() -> bool:
    return bool(get_database_url() and HAS_PSYCOPG2)


def get_connection():
    if using_postgres():
        conn = psycopg2.connect(get_database_url())
        return conn
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def _ph() -> str:
    """Placeholder: %s for PostgreSQL, ? for SQLite."""
    return "%s" if using_postgres() else "?"


def _cur(conn):
    if using_postgres():
        return conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    return conn.cursor()


def init_db():
    """Creates tables if they don't exist yet."""
    conn = get_connection()
    cur = _cur(conn)

    if using_postgres():
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS habits (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                name TEXT NOT NULL,
                goal INTEGER NOT NULL DEFAULT 20,
                UNIQUE(user_id, name)
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS checkins (
                id SERIAL PRIMARY KEY,
                habit_id INTEGER NOT NULL REFERENCES habits(id) ON DELETE CASCADE,
                check_date TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0,
                UNIQUE(habit_id, check_date)
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                token TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
    else:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS habits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                goal INTEGER NOT NULL DEFAULT 20,
                UNIQUE(user_id, name),
                FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS checkins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                habit_id INTEGER NOT NULL,
                check_date TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0,
                UNIQUE(habit_id, check_date),
                FOREIGN KEY (habit_id) REFERENCES habits (id) ON DELETE CASCADE
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                token TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
            )
        """)

    conn.commit()
    conn.close()


def seed_default_habits(user_id: int):
    """Adds 10 starter habits the first time a user signs up."""
    defaults = [
        ("Morning Walk (30 mins)", 25),
        ("Drink 2L Water", 30),
        ("Read 20 Pages", 20),
        ("Study Python / ML", 22),
        ("No Sugar", 20),
        ("Journal / Gratitude", 25),
        ("Sleep Before 11 PM", 24),
        ("Workout / Yoga", 18),
        ("Meditation (10 mins)", 25),
        ("Plan Tomorrow", 26),
    ]
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    for name, goal in defaults:
        if using_postgres():
            cur.execute(
                f"INSERT INTO habits (user_id, name, goal) VALUES ({p}, {p}, {p}) ON CONFLICT (user_id, name) DO NOTHING",
                (user_id, name, goal),
            )
        else:
            cur.execute(
                f"INSERT OR IGNORE INTO habits (user_id, name, goal) VALUES ({p}, {p}, {p})",
                (user_id, name, goal),
            )
    conn.commit()
    conn.close()


def get_habits(user_id: int):
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(
        f"SELECT id, name, goal FROM habits WHERE user_id = {p} ORDER BY id",
        (user_id,),
    )
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def save_habit(user_id: int, name: str, goal: int):
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(
        f"""
        INSERT INTO habits (user_id, name, goal) VALUES ({p}, {p}, {p})
        ON CONFLICT(user_id, name) DO UPDATE SET goal = EXCLUDED.goal
        """,
        (user_id, name.strip(), int(goal)),
    )
    conn.commit()
    conn.close()


def delete_habit(habit_id: int):
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(f"DELETE FROM checkins WHERE habit_id = {p}", (habit_id,))
    cur.execute(f"DELETE FROM habits WHERE id = {p}", (habit_id,))
    conn.commit()
    conn.close()


def get_month_checkins(user_id: int, year: int, month: int):
    """Returns a dict mapping (habit_id, day_int) -> True/False."""
    prefix = f"{year:04d}-{month:02d}-"
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(
        f"""
        SELECT c.habit_id, c.check_date, c.done
        FROM checkins c
        JOIN habits h ON h.id = c.habit_id
        WHERE h.user_id = {p} AND c.check_date LIKE {p}
        """,
        (user_id, f"{prefix}%"),
    )
    rows = cur.fetchall()
    conn.close()
    result = {}
    for r in rows:
        day_int = int(r["check_date"].split("-")[2])
        result[(r["habit_id"], day_int)] = bool(r["done"])
    return result


def set_checkin(habit_id: int, year: int, month: int, day: int, done: bool):
    date_str = f"{year:04d}-{month:02d}-{day:02d}"
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(
        f"""
        INSERT INTO checkins (habit_id, check_date, done) VALUES ({p}, {p}, {p})
        ON CONFLICT(habit_id, check_date) DO UPDATE SET done = EXCLUDED.done
        """,
        (habit_id, date_str, 1 if done else 0),
    )
    conn.commit()
    conn.close()


def reset_month_checkins(user_id: int, year: int, month: int):
    prefix = f"{year:04d}-{month:02d}-"
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(
        f"""
        DELETE FROM checkins
        WHERE check_date LIKE {p}
          AND habit_id IN (SELECT id FROM habits WHERE user_id = {p})
        """,
        (f"{prefix}%", user_id),
    )
    conn.commit()
    conn.close()


# ---------------------------------------------------------
# Passwordless Gmail OTP Authentication
# ---------------------------------------------------------
def is_valid_email(text: str) -> bool:
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", text.strip()))


def generate_otp() -> str:
    return f"{random.randint(100000, 999999)}"


def send_otp_email(to_email: str, otp_code: str, sender_email: str, app_password: str) -> tuple[bool, str]:
    """Sends a 6-digit OTP via Gmail SMTP using a Google App Password."""
    msg = EmailMessage()
    msg["Subject"] = f"Your Habit Tracker Login Code: {otp_code}"
    msg["From"] = sender_email
    msg["To"] = to_email
    msg.set_content(
        f"Hello,\n\n"
        f"Your 6-digit one-time login code for Habit Tracker is: {otp_code}\n\n"
        f"This code expires in 10 minutes.\n"
        f"If you did not request this code, you can safely ignore this email."
    )
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(sender_email, app_password)
            smtp.send_message(msg)
        return True, ""
    except Exception as e:
        return False, str(e)


def get_or_create_email_user(email: str) -> int:
    """Finds an existing user by email or auto-creates a new account with 10 starter habits."""
    email = email.strip().lower()
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(f"SELECT id FROM users WHERE username = {p}", (email,))
    row = cur.fetchone()
    if row:
        conn.close()
        return row["id"]

    if using_postgres():
        cur.execute(
            f"INSERT INTO users (username, password_hash) VALUES ({p}, {p}) RETURNING id",
            (email, "EMAIL_OTP_AUTH"),
        )
        user_id = cur.fetchone()["id"]
    else:
        cur.execute(
            f"INSERT INTO users (username, password_hash) VALUES ({p}, {p})",
            (email, "EMAIL_OTP_AUTH"),
        )
        user_id = cur.lastrowid

    conn.commit()
    conn.close()
    seed_default_habits(user_id)
    return user_id


# ---------------------------------------------------------
# Persistent Session Tokens
# ---------------------------------------------------------
def create_session_token(user_id: int) -> str:
    token = secrets.token_urlsafe(32)
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(
        f"INSERT INTO sessions (token, user_id) VALUES ({p}, {p})",
        (token, user_id),
    )
    conn.commit()
    conn.close()
    return token


def get_user_by_token(token: str):
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(
        f"""
        SELECT u.id, u.username
        FROM sessions s
        JOIN users u ON u.id = s.user_id
        WHERE s.token = {p}
        """,
        (token,),
    )
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def delete_session_token(token: str):
    conn = get_connection()
    cur = _cur(conn)
    p = _ph()
    cur.execute(f"DELETE FROM sessions WHERE token = {p}", (token,))
    conn.commit()
    conn.close()


# ---------------------------------------------------------
# Legacy Password Helpers (kept only if needed later)
# ---------------------------------------------------------
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()