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
