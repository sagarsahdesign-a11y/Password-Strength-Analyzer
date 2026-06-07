import sqlite3
import bcrypt
import os

DB_FILE = 'passwords.db'

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DB_FILE):
        conn = get_db_connection()
        with conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS password_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
        conn.close()

def is_password_in_history(plain_password):
    """
    Checks if the given plaintext password matches any hash in the database.
    Note: In a real app with users, this would filter by user_id.
    Since this is a standalone tool, we'll check against all stored hashes.
    Warning: As the database grows, checking all hashes becomes very slow.
    For this internship project demo, we will limit the check to the last 100 passwords.
    """
    conn = get_db_connection()
    try:
        # Fetch the most recent 100 hashes to prevent performance issues
        cursor = conn.execute('SELECT password_hash FROM password_history ORDER BY id DESC LIMIT 100')
        rows = cursor.fetchall()
        
        # Convert plain_password to bytes for bcrypt
        password_bytes = plain_password.encode('utf-8')
        
        for row in rows:
            stored_hash = row['password_hash'].encode('utf-8')
            if bcrypt.checkpw(password_bytes, stored_hash):
                return True
        return False
    finally:
        conn.close()

def save_password_to_history(plain_password):
    """
    Hashes the password and saves it to the database.
    """
    password_bytes = plain_password.encode('utf-8')
    # Generate salt and hash
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password_bytes, salt).decode('utf-8')
    
    conn = get_db_connection()
    try:
        with conn:
            conn.execute('INSERT INTO password_history (password_hash) VALUES (?)', (password_hash,))
    finally:
        conn.close()
