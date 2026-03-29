from database import connect_db


def get_user_records(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, mood, stress_level, sleep_hours, energy_level, notes, log_date, recommendation
    FROM wellbeing_logs
    WHERE user_id = ?
    ORDER BY id DESC
    """, (user_id,))

    records = cursor.fetchall()
    conn.close()

    return records


def delete_record(record_id, user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM wellbeing_logs
    WHERE id = ? AND user_id = ?
    """, (record_id, user_id))

    conn.commit()
    conn.close()

    return True


def update_record(record_id, user_id, mood, stress, sleep, energy, notes):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE wellbeing_logs
    SET mood = ?, stress_level = ?, sleep_hours = ?, energy_level = ?, notes = ?
    WHERE id = ? AND user_id = ?
    """, (mood, stress, sleep, energy, notes, record_id, user_id))

    conn.commit()
    conn.close()

    return True