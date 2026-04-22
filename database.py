import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chatbot.db')


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            intent_tag TEXT,
            confidence REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message_id INTEGER,
            rating INTEGER CHECK(rating IN (1, -1)),
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (message_id) REFERENCES chat_logs(id)
        )
    ''')
    conn.commit()
    conn.close()


def log_conversation(user_message, bot_response, intent_tag=None, confidence=None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO chat_logs (user_message, bot_response, intent_tag, confidence)
        VALUES (?, ?, ?, ?)
    ''', (user_message, bot_response, intent_tag, confidence))
    conn.commit()
    last_id = cursor.lastrowid
    conn.close()
    return last_id


def log_feedback(message_id, rating):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO feedback (message_id, rating) VALUES (?, ?)
    ''', (message_id, rating))
    conn.commit()
    conn.close()


def get_chat_history(limit=50):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT cl.id, cl.user_message, cl.bot_response, cl.intent_tag,
               cl.confidence, cl.timestamp,
               (SELECT SUM(f.rating) FROM feedback f WHERE f.message_id = cl.id) as feedback_score
        FROM chat_logs cl
        ORDER BY cl.timestamp DESC
        LIMIT ?
    ''', (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_stats():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) as total_messages FROM chat_logs')
    total = cursor.fetchone()[0]

    cursor.execute('''
        SELECT intent_tag, COUNT(*) as count
        FROM chat_logs
        WHERE intent_tag IS NOT NULL
        GROUP BY intent_tag
        ORDER BY count DESC
        LIMIT 5
    ''')
    top_intents = [dict(row) for row in cursor.fetchall()]

    cursor.execute('SELECT AVG(confidence) as avg_confidence FROM chat_logs WHERE confidence > 0')
    avg_conf = cursor.fetchone()[0] or 0

    cursor.execute('SELECT COUNT(*) FROM feedback WHERE rating = 1')
    positive = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM feedback WHERE rating = -1')
    negative = cursor.fetchone()[0]

    conn.close()
    return {
        'total_messages': total,
        'top_intents': top_intents,
        'avg_confidence': round(avg_conf, 2),
        'positive_feedback': positive,
        'negative_feedback': negative
    }


def clear_history():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM feedback')
    cursor.execute('DELETE FROM chat_logs')
    conn.commit()
    conn.close()


if __name__ == '__main__':
    init_db()
    print("Database initialized successfully!")
