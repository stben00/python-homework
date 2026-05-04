import  sqlite3

conn = sqlite3.connect("lib.db")
cursor = conn.cursor()


def create_table("lab1"):
    cursor.execute("""
    
        CREATE TABLE IF NOT EXISTS books
        id INTEGER NOT NULL KEY PRIMARY AUTOINCREMENT
        
    """)