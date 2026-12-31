
import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "smart_farming.db"


# =====================================================
# 1. CREATE DATABASE TABLES
# =====================================================

def create_tables():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Prediction history

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prediction_type TEXT,
            result TEXT,
            confidence REAL,
            created_at TEXT
        )
    """)

    # Farm records

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS farm_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farm_name TEXT,
            crop_name TEXT,
            area_acre REAL,
            sowing_date TEXT,
            harvest_date TEXT,
            irrigation_method TEXT,
            notes TEXT
        )
    """)

    # Finance records

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS farm_finance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            record_type TEXT,
            category TEXT,
            amount REAL,
            record_date TEXT,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close()


# =====================================================
# 2. PREDICTION HISTORY
# =====================================================

def save_prediction(
    prediction_type,
    result,
    confidence=0
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO prediction_history
        (
            prediction_type,
            result,
            confidence,
            created_at
        )
        VALUES (?, ?, ?, ?)
    """, (
        prediction_type,
        result,
        confidence,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query("""
        SELECT
            id,
            prediction_type,
            result,
            confidence,
            created_at
        FROM prediction_history
        ORDER BY id DESC
    """, conn)

    conn.close()

    return df.values.tolist()


# =====================================================
# 3. ADD FARM RECORD
# =====================================================

def add_farm_record(
    farm_name,
    crop_name,
    area_acre,
    sowing_date,
    harvest_date,
    irrigation_method,
    notes
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO farm_records (
            farm_name,
            crop_name,
            area_acre,
            sowing_date,
            harvest_date,
            irrigation_method,
            notes
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        farm_name,
        crop_name,
        area_acre,
        str(sowing_date),
        str(harvest_date),
        irrigation_method,
        notes
    ))

    conn.commit()
    conn.close()


# =====================================================
# 4. GET FARM RECORDS
# =====================================================

def get_farm_records():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query("""
        SELECT *
        FROM farm_records
        ORDER BY id DESC
    """, conn)

    conn.close()

    return df


# =====================================================
# 5. UPDATE FARM RECORD
# =====================================================

def update_farm_record(
    record_id,
    farm_name,
    crop_name,
    area_acre,
    sowing_date,
    harvest_date,
    irrigation_method,
    notes
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE farm_records
        SET
            farm_name = ?,
            crop_name = ?,
            area_acre = ?,
            sowing_date = ?,
            harvest_date = ?,
            irrigation_method = ?,
            notes = ?
        WHERE id = ?
    """, (
        farm_name,
        crop_name,
        area_acre,
        str(sowing_date),
        str(harvest_date),
        irrigation_method,
        notes,
        record_id
    ))

    conn.commit()
    conn.close()


# =====================================================
# 6. DELETE FARM RECORD
# =====================================================

def delete_farm_record(record_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM farm_records
        WHERE id = ?
    """, (record_id,))

    conn.commit()
    conn.close()


# =====================================================
# 7. ADD FINANCIAL RECORD
# =====================================================

def add_finance_record(
    record_type,
    category,
    amount,
    record_date,
    notes
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO farm_finance (
            record_type,
            category,
            amount,
            record_date,
            notes
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        record_type,
        category,
        amount,
        str(record_date),
        notes
    ))

    conn.commit()
    conn.close()


# =====================================================
# 8. GET FINANCIAL RECORDS
# =====================================================

def get_finance_records():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query("""
        SELECT *
        FROM farm_finance
        ORDER BY id DESC
    """, conn)

    conn.close()

    return df


# =====================================================
# 9. INITIALIZE DATABASE
# =====================================================

create_tables()
