# This is a rule-based recommendation system.
# The application uses simple rule-based logic to generate supportive recommendations 
# based on the student’s daily wellbeing input.

from database import connect_db
from utils import get_current_date, get_current_datetime

FOLLOW_UP_QUESTIONS = {
    "academic_stress": [
        "Do you feel overwhelmed with assignments or deadlines?",
        "Are there specific school tasks or subjects you are struggling with?",
        "Do you feel like you have enough time to rest between school tasks?"
    ],
    "low_mood": [
        "Have you felt emotionally low or down recently?",
        "Do you feel supported by friends or family right now?",
        "Has something personal (family, friends, relationships) been affecting you?"
    ],
    "fatigue": [
        "Have you been feeling tired for several days now?",
        "Do you feel like you are doing too many things at once?",
        "Do you feel properly rested after sleep?"
    ],
    "stable": [
        "Do you feel balanced in your daily activities right now?",
        "Is there anything small that has still been bothering you?",
        "Are you taking time to care for yourself regularly?"
    ]
}

def determine_followup_category(mood, stress_level, sleep_hours, energy_level):
    mood = mood.lower()

    if stress_level >= 7:
        return "academic_stress"

    elif mood == "sad":
        return "low_mood"

    elif sleep_hours < 5 or energy_level <= 4:
        return "fatigue"

    else:
        return "stable"
    
def get_followup_questions(category):
    return FOLLOW_UP_QUESTIONS.get(category, [])

def convert_answer_to_score(answer):
    scores = {
        "Not at all": 0,
        "A little": 1,
        "A lot": 2
    }
    return scores.get(answer, 0)

def score_followup_answers(answer_list):
    return [convert_answer_to_score(answer) for answer in answer_list]

def generate_followup_recommendation(category, mood, stress_level, sleep_hours, energy_level, answers):
    scores = score_followup_answers(answers)
    total_score = sum(scores)

    if category == "academic_stress":
        if total_score >= 5:
            return (
                "It sounds like school pressure is weighing heavily on you right now. "
                "You may be dealing with too many tasks at once and not getting enough time to rest. "
                "Try breaking your work into smaller steps, resting between tasks, and asking for help when you need it."
            )
        elif total_score >= 3:
            return (
                "It seems like academics are causing you some stress, even if it may not feel completely overwhelming yet. "
                "Try to organize your work in smaller parts and make room for short breaks so the pressure does not build up."
            )
        else:
            return (
                "You seem to be managing your academic responsibilities fairly well, but it is still important to balance your work with proper rest. "
                "Keep checking in with yourself and avoid waiting until stress builds up."
            )
    elif category == "low_mood":
        if total_score >= 5:
            return (
                "It sounds like personal or emotional issues may be affecting you deeply right now. "
                "Please remember that you do not have to carry everything alone. "
                "Talking to someone you trust and giving yourself time to rest emotionally may really help."
            )
        elif total_score >= 3:
            return (
                "It seems like some personal concerns may be affecting your mood. "
                "Try to be gentle with yourself, take small moments to breathe, and reach out to someone supportive if you can."
            )
        else:
            return (
                "You may be feeling a little emotionally stretched, but it also seems like there is some balance present. "
                "Keep making time for yourself and paying attention to what affects your mood."
            )
    elif category == "fatigue":
        if total_score >= 5:
            return (
                "It seems like you may be mentally and physically worn out right now. "
                "Trying to manage too many things without proper rest can leave you drained. "
                "Please slow down where possible, rest properly, and reduce unnecessary pressure on yourself."
            )
        elif total_score >= 3:
            return (
                "You appear to be somewhat tired and possibly juggling too much at once. "
                "A little more rest and a more balanced routine may help improve your energy."
            )
        else:
            return (
                "You may just need a little more recovery and balance in your routine. "
                "Keep paying attention to your sleep and energy so you do not become too drained."
            )
    else:  # stable
        if total_score >= 4:
            return (
                "Even though you seem relatively stable, it looks like there are still a few things affecting your balance. "
                "Try to keep caring for yourself consistently and address small concerns before they grow bigger."
            )
        else:
            return (
                "You seem to be doing fairly well right now, and that is something to appreciate. "
                "Keep maintaining the habits and relationships that help you feel balanced and supported."
            )

def generate_recommendation(mood, stress_level, sleep_hours, energy_level):
    mood = mood.lower()

    if mood == "sad" and stress_level >= 7:
        return (
            "It seems like today might have been quite difficult for you. "
            "You don’t have to handle everything alone — consider reaching out to someone you trust. "
            "Even small moments of rest can help you feel a bit better."
        )

    if sleep_hours < 5 and energy_level <= 4:
        return (
            "You seem quite tired today. Your body may need more rest. "
            "Try to take things a little slower, stay hydrated, and give yourself permission to recharge."
        )

    if stress_level >= 8:
        return (
            "Your stress level seems quite high. It might help to take short breaks, "
            "practice deep breathing, or step away briefly from stressful tasks. "
            "You’re doing your best, and that matters."
        )

    if mood == "happy" and stress_level <= 4 and sleep_hours >= 7:
        return (
            "You seem to be in a really good state today. That’s great to see. "
            "Keep maintaining these healthy habits and continue doing what works for you."
        )

    return (
        "You’re doing okay, but remember to balance your activities with enough rest. "
        "Take care of yourself and don’t ignore how you feel — small adjustments can make a big difference."
    )


def save_checkin(user_id, mood, stress_level, sleep_hours, energy_level, notes, recommendation=None):
    conn = connect_db()
    cursor = conn.cursor()

    if recommendation is None:
        recommendation = generate_recommendation(mood, stress_level, sleep_hours, energy_level)

    log_date = get_current_date()
    created_at = get_current_datetime()

    cursor.execute("""
    INSERT INTO wellbeing_logs (
        user_id, mood, stress_level, sleep_hours, energy_level, notes,
        recommendation, log_date, created_at
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id, mood, stress_level, sleep_hours, energy_level, notes,
        recommendation, log_date, created_at
    ))

    conn.commit()
    conn.close()

    return True, recommendation