# database.py
import sqlite3
import json

DB_PATH = "readings.db"

def init_db():
    """Create the readings table if it doesn't exist"""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lat REAL,
            lng REAL,
            pH REAL,
            nitrogen TEXT,
            phosphorus TEXT,
            potassium TEXT,
            pH_label TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_reading(lat, lng, pH, nitrogen, phosphorus, potassium, pH_label):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT INTO readings (lat, lng, pH, nitrogen, phosphorus, potassium, pH_label)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (lat, lng, pH, nitrogen, phosphorus, potassium, pH_label))
    conn.commit()
    conn.close()

def get_all_readings():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.execute("""
        SELECT lat, lng, pH, nitrogen, pH_label FROM readings
    """)
    rows = cursor.fetchall()
    conn.close()
    return [
        {"lat": r[0], "lng": r[1], "pH": r[2], "nitrogen": r[3], "pH_label": r[4]}
        for r in rows
    ]

def seed_fake_readings():
    """Seed 15 fake readings around Anantapur for demo"""
    import random
    # Anantapur is at 14.6819° N, 77.6006° E
    base_lat, base_lng = 14.6819, 77.6006

    fake_data = [
        (5.5, "Low",    "acidic"),
        (6.5, "Medium", "neutral"),
        (7.5, "Low",    "alkaline"),
        (5.0, "Low",    "acidic"),
        (6.8, "High",   "neutral"),
        (5.2, "Medium", "acidic"),
        (7.8, "Low",    "alkaline"),
        (6.2, "Low",    "neutral"),
        (5.8, "Medium", "acidic"),
        (6.9, "Medium", "neutral"),
        (4.8, "Low",    "acidic"),
        (7.2, "Medium", "alkaline"),
        (6.4, "High",   "neutral"),
        (5.3, "Low",    "acidic"),
        (7.6, "Low",    "alkaline"),
    ]

    conn = sqlite3.connect(DB_PATH)
    for pH, nitrogen, pH_label in fake_data:
        lat = base_lat + random.uniform(-0.05, 0.05)
        lng = base_lng + random.uniform(-0.05, 0.05)
        conn.execute("""
            INSERT INTO readings (lat, lng, pH, nitrogen, phosphorus, potassium, pH_label)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (lat, lng, pH, nitrogen, "Medium", "Low", pH_label))
    conn.commit()
    conn.close()
    print("✅ Seeded 15 fake readings around Anantapur")