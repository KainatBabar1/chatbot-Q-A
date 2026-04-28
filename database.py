import sqlite3

def init_db():
    conn = sqlite3.connect('chat_data.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            content TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_message(role, content):
    conn = sqlite3.connect('chat_data.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO chat_history (role, content) VALUES (?, ?)', (role, content))
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect('chat_data.db')
    cursor = conn.cursor()
    cursor.execute('SELECT role, content FROM chat_history ORDER BY timestamp ASC')
    rows = cursor.fetchall()
    conn.close()
    # Format for OpenAI API
    return [{"role": r, "content": c} for r, c in rows]