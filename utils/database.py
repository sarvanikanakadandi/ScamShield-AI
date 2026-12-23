
import sqlite3

DATABASE_NAME = "scamshield.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scan_time TEXT NOT NULL,
            scan_type TEXT NOT NULL,
            status TEXT NOT NULL,
            risk_score INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_scan(scan_time, scan_type, status, risk_score):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scan_history
        (scan_time, scan_type, status, risk_score)
        VALUES (?, ?, ?, ?)
    """, (scan_time, scan_type, status, risk_score))

    connection.commit()
    connection.close()


def get_all_scans():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT scan_time, scan_type, status, risk_score
        FROM scan_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    connection.close()

    return [
        {
            "Time": row[0],
            "Type": row[1],
            "Status": row[2],
            "Risk Score": row[3]
        }
        for row in records
    ]


def delete_all_scans():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM scan_history")

    connection.commit()
    connection.close()
