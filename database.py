import sqlite3

DB_NAME = "/data/traffic.db"

def create_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS packets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            src_ip TEXT,
            dst_ip TEXT,
            protocol TEXT,
            size INTEGER
        )
    """)
    conn.commit()
    conn.close()

def insert_packet(src_ip, dst_ip, protocol, size):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO packets (src_ip, dst_ip, protocol, size)
        VALUES (?, ?, ?, ?)
    """, (src_ip, dst_ip, protocol, size))
    conn.commit()
    conn.close()
