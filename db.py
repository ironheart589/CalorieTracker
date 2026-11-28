import sqlite3 as sql

DB_FILE = "calories.db"
def init_db(DEFAULT_GOAL = 2000, DB_FILE = DB_FILE):
    conn = None
    try:
        conn = sql.connect(DB_FILE)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS calories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                food TEXT NOT NULL,
                calories REAL NOT NULL,
                meal_type TEXT NOT NULL,
                date TEXT NOT NULL,
                note TEXT
            )
        ''')
        conn.commit()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT
            )
        ''')
        query = "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)"
        cursor.execute(query, ("daily_calorie_goal", str(DEFAULT_GOAL)))
        conn.commit()
    except sql.Error as e:
        print(f"Error raised: {e}")
    else:
        conn.close()
