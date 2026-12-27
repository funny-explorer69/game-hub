import sqlite3
from pathlib import Path

direc = Path(__file__).resolve().parent.parent
db_path = direc / "database" / "users.db"

def get_connection():
    conn = sqlite3.connect(db_path)
    return conn
def add_user(username,email,password):
    if check_user(username):
        return {"response":"user with that username already exists"}
    pass
def check_user(username): # should check if user exists in database
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
        SELECT * FROM USERS WHERE USERNAME = ?""",(username,)
        )
        result = cursor.fetchone()
        if result != None:
            return True
        return False
    finally:
        conn.close()
def correct_pass(username,password): # should check if the hash is same as in db
    return True # -- testing --
    