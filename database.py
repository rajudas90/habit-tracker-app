import sqlite3
from pathlib import Path
import hashlib


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def create_user(username: str, password: str):
    """Creates a new user and seeds 10 starter habits. Returns (user_id, error_msg)."""
    username = username.strip().lower()
    if len(username) < 3:
        return None, "Username must be at least 3 characters."
    if len(password) < 4:
        return None, "Password must be at least 4 characters."

    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, hash_password(password)),
        )
        user_id = cur.lastrowid
        conn.commit()
        conn.close()
        seed_default_habits(user_id)
        return user_id, None
    except sqlite3.IntegrityError:
        conn.close()
        return None, "That username is already taken. Try another one."


def verify_user(username: str, password: str):
    """Returns user_id if credentials match, otherwise None."""
    username = username.strip().lower()
    conn = get_connection()
    row = conn.execute(
        "SELECT id, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    conn.close()
    if row and row["password_hash"] == hash_password(password):
        return row["id"]
    return None

DB_PATH = Path(__file__).parent / "habits.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Creates tables if they don't exist yet."""
    conn = get_connection()
    cur = conn.cursor()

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
    cur = conn.cursor()
    for name, goal in defaults:
        cur.execute(
            "INSERT OR IGNORE INTO habits (user_id, name, goal) VALUES (?, ?, ?)",
            (user_id, name, goal),
        )
    conn.commit()
    conn.close()


def get_habits(user_id: int):
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, name, goal FROM habits WHERE user_id = ? ORDER BY id",
        (user_id,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def save_habit(user_id: int, name: str, goal: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO habits (user_id, name, goal) VALUES (?, ?, ?)
        ON CONFLICT(user_id, name) DO UPDATE SET goal = excluded.goal
        """,
        (user_id, name.strip(), int(goal)),
    )
    conn.commit()
    conn.close()


def delete_habit(habit_id: int):
    conn = get_connection()
    conn.execute("DELETE FROM checkins WHERE habit_id = ?", (habit_id,))
    conn.execute("DELETE FROM habits WHERE id = ?", (habit_id,))
    conn.commit()
    conn.close()


def get_month_checkins(user_id: int, year: int, month: int):
    """Returns a dict mapping (habit_id, day_int) -> True/False."""
    prefix = f"{year:04d}-{month:02d}-"
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT c.habit_id, c.check_date, c.done
        FROM checkins c
        JOIN habits h ON h.id = c.habit_id
        WHERE h.user_id = ? AND c.check_date LIKE ?
        """,
        (user_id, f"{prefix}%"),
    ).fetchall()
    conn.close()
    result = {}
    for r in rows:
        day_int = int(r["check_date"].split("-")[2])
        result[(r["habit_id"], day_int)] = bool(r["done"])
    return result


def set_checkin(habit_id: int, year: int, month: int, day: int, done: bool):
    date_str = f"{year:04d}-{month:02d}-{day:02d}"
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO checkins (habit_id, check_date, done) VALUES (?, ?, ?)
        ON CONFLICT(habit_id, check_date) DO UPDATE SET done = excluded.done
        """,
        (habit_id, date_str, 1 if done else 0),
    )
    conn.commit()
    conn.close()


def reset_month_checkins(user_id: int, year: int, month: int):
    prefix = f"{year:04d}-{month:02d}-"
    conn = get_connection()
    conn.execute(
        """
        DELETE FROM checkins
        WHERE check_date LIKE ?
          AND habit_id IN (SELECT id FROM habits WHERE user_id = ?)
        """,
        (f"{prefix}%", user_id),
    )

    conn.commit()
    conn.close()

def reset_month_checkins(user_id: int, year: int, month: int):
    prefix = f"{year:04d}-{month:02d}-"
    conn = get_connection()
    conn.execute(
        """
        DELETE FROM checkins
        WHERE check_date LIKE ?
          AND habit_id IN (SELECT id FROM habits WHERE user_id = ?)
        """,
        (f"{prefix}%", user_id),
    )
    conn.commit()
    conn.close()


import hashlib


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def create_user(username: str, password: str):
    """Creates a new user and seeds 10 starter habits. Returns (user_id, error_msg)."""
    username = username.strip().lower()
    if len(username) < 3:
        return None, "Username must be at least 3 characters."
    if len(password) < 4:
        return None, "Password must be at least 4 characters."

    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, hash_password(password)),
        )
        user_id = cur.lastrowid
        conn.commit()
        conn.close()
        seed_default_habits(user_id)
        return user_id, None
    except sqlite3.IntegrityError:
        conn.close()
        return None, "That username is already taken. Try another one."


def verify_user(username: str, password: str):
    """Returns user_id if credentials match, otherwise None."""
    username = username.strip().lower()
    conn = get_connection()
    row = conn.execute(
        "SELECT id, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    conn.close()
    if row and row["password_hash"] == hash_password(password):
        return row["id"]
    return None