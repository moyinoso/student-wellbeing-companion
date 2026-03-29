from database import connect_db


def analyze_user_data(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT mood, stress_level, sleep_hours, energy_level
    FROM wellbeing_logs
    WHERE user_id = ?
    """, (user_id,))

    records = cursor.fetchall()
    conn.close()

    if not records:
        return None, "No data available for analysis."

    total_stress = 0
    total_sleep = 0
    mood_count = {}

    for mood, stress, sleep, energy in records:
        total_stress += stress
        total_sleep += sleep

        mood = mood.lower()
        if mood in mood_count:
            mood_count[mood] += 1
        else:
            mood_count[mood] = 1

    avg_stress = total_stress / len(records)
    avg_sleep = total_sleep / len(records)

    most_common_mood = max(mood_count, key=mood_count.get)

    summary = (
        f"Average Stress Level: {avg_stress:.1f}\n"
        f"Average Sleep Hours: {avg_sleep:.1f}\n"
        f"Most Frequent Mood: {most_common_mood.capitalize()}"
    )

    # Recommendation logic
    if avg_stress >= 7:
        recommendation = (
            "Over time, your stress levels appear to be quite high. "
            "It might be helpful to slow things down a little, take regular breaks, "
            "and consider talking to someone you trust or a counselor for support."
        )

    elif avg_sleep < 5:
        recommendation = (
            "It looks like you may not be getting enough sleep consistently. "
            "Improving your sleep routine could make a big difference in your energy, mood, and focus."
        )

    elif most_common_mood == "sad":
        recommendation = (
            "You seem to be experiencing low moods quite often. "
            "You’re not alone in this — consider talking to someone or engaging in activities that bring you comfort."
        )

    elif avg_stress <= 4 and avg_sleep >= 7:
        recommendation = (
            "You seem to be maintaining a healthy balance between rest and activity. "
            "Keep up these positive habits — they are contributing to your wellbeing."
        )

    else:
        recommendation = (
            "Your overall wellbeing appears moderate. "
            "With small improvements in rest, stress management, and daily habits, you can feel even better."
        )
    return summary, recommendation
def get_dashboard_summary(user_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT mood, stress_level, log_date
    FROM wellbeing_logs
    WHERE user_id = ?
    ORDER BY id DESC
    """, (user_id,))

    records = cursor.fetchall()
    conn.close()

    if not records:
        return {
            "total": 0,
            "latest_mood": "No data",
            "latest_date": "No data",
            "avg_stress": "No data"
        }

    total = len(records)
    latest_mood = records[0][0]
    latest_date = records[0][2]

    total_stress = sum([r[1] for r in records])
    avg_stress = round(total_stress / total, 1)

    return {
        "total": total,
        "latest_mood": latest_mood,
        "latest_date": latest_date,
        "avg_stress": avg_stress
    }