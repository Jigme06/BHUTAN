from pathlib import Path 
import sqlite3

DB_PATH = Path(__file__).resolve().parent/"gmc.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db()->None:

    sql = """
        CREATE TABLE IF NOT EXISTS weather_snapshots(
        latitude REAL NOT NULL,
        longitude REAL NOT NULL,
        temp_c REAL NOT NULL,
        precipitation REAL NOT NULL,
        fetched_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """

    conn = get_connection()
    try:
        conn.execute(sql)
        conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        print( "FAILED")
        raise
    finally:
        conn.close()

def fetch_weather(limit : int = 10):

    sql  = """
        SELECT 
        latitude,
        longitude,
        temp_c,
        precipitation,
        fetched_At
        FROM weather_snapshots
        ORDER BY rowid DESC
        LIMIT ?;
        """

    conn = get_connection()
    try:
        rows = conn.execute(sql,(limit,))
        return [dict(row) for row in rows]
    except sqlite3.Error:
        print("failed")
        raise
    finally:
        conn.close()

def insert_weather(
        latitude:float,
        longitude:float,
        temp_c : float,
        precipitation : float
) -> None:

    sql = """
        INSERT INTO weather_snapshots (
        latitude,
        longitude,
        temp_c,
        precipitation
        )
        VALUES (?,?,?,?);
        """

    conn = get_connection()

    try:
        conn.execute(sql, (latitude,longitude,temp_c,precipitation))
        conn.commit()
    except sqlite3.Error:
        conn.rollback()
        print("failed")
        raise
    finally:
        conn.close()                     










