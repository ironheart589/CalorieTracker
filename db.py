import sqlite3 as sql, os

DB_FILE = "calories.db"
DB_EXISTS = os.path.exists(DB_FILE)
def init_db(DEFAULT_GOAL = 2000, DB_FILE = DB_FILE):
    conn = None
    try:
        conn = sql.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                food TEXT NOT NULL,
                calories REAL NOT NULL,
                meal_type TEXT NOT NULL,
                date TEXT NOT NULL,
                note TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT
            )
        ''')
        query = "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)"
        global GOAL_KEY
        GOAL_KEY = "daily_calorie_goal"
        cursor.execute(query, (GOAL_KEY, str(DEFAULT_GOAL)))
        conn.commit()
    except sql.Error as e:
        print(f"Error raised: {e}")
    finally:
        if conn is not None:
            conn.close()

def add_entry(food, calories, meal_type, date, note="", DB_FILE = DB_FILE):
    conn = None
    try:
        conn = sql.connect(DB_FILE)
        cur = conn.cursor()
        query = "INSERT INTO entries (food, calories, meal_type, date, note) VALUES (?, ?, ?, ?, ?)"
        if food == "":
            raise Exception("Food cannot be empty")
        cur.execute(query, (food, float(calories), meal_type, date, note))
        cur.lastrowid()
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        if conn is not None:
            conn.close()

