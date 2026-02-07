import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'triage_users.db')

def list_users():
    if not os.path.exists(DB_PATH):
        print('Database not found:', DB_PATH)
        return

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT id, email, created_at FROM users ORDER BY id')
    rows = cur.fetchall()
    if not rows:
        print('No users found')
    else:
        print('Users:')
        for r in rows:
            print(r)
    conn.close()

if __name__ == "__main__":
    list_users()
