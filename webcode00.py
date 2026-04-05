# ==============================
# Reflection & Self-Assessment Survey (FINAL VERSION)
# ==============================

import streamlit as st
import json
from datetime import datetime
import os

# -------- VARIABLES --------
version_float = 1.2
allowed_ext = {".json"}
used_files = set()
student_record = {}
frozen_allowed = frozenset(allowed_ext)

# -------- SESSION STATE --------
if "step" not in st.session_state:
    st.session_state.step = 1

if "answers" not in st.session_state:
    st.session_state.answers = []

# -------- QUESTIONS --------
questions = [
    {"q": "How often do you reflect on your daily learning?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "How often do you analyze your mistakes?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you set clear learning goals?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you evaluate your academic performance?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you adjust your study methods?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you feel motivated to improve?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you manage your study time well?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you follow your study plans?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you avoid procrastination?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you understand your strengths?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you understand your weaknesses?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you plan improvements after exams?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you reflect on feedback from teachers?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you actively try to improve weak areas?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]},
    {"q": "Do you stay consistent in learning habits?", "opts": [("Always",0),("Often",1),("Sometimes",2),("Rarely",3),("Never",4)]}
]

levels = {
    "Excellent Reflection": (0, 15),
    "Good Reflection": (16, 30),
    "Moderate Reflection": (31, 45),
    "Weak Reflection": (46, 60),
    "Poor Reflection": (61, 100)
}

# -------- FUNCTIONS --------
def validate_name(name):
    valid = True
    for ch in name:
        if not (ch.isalpha() or ch in "-' "):
            valid = False
    return valid and name != ""

def validate_dob(dob):
    try:
        datetime.strptime(dob, "%Y-%m-%d")
        return True
    except:
        return False

def interpret_score(score):
    for level, (low, high) in levels.items():
        if low <= score <= high:
            return level
    return "Unknown"

def save_file(filename, data):
    ext = os.path.splitext(filename)[1]
    if ext not in frozen_allowed:
        return False
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    used_files.add(filename)
    return True

# -------- UI --------
st.title("📊 Reflection Survey")

# -------- STEP 1: USER DATA --------
if st.session_state.step == 1:

    st.subheader("Step 1: Enter your details")

    name = st.text_input("Name")
    surname = st.text_input("Surname")
    dob = st.text_input("DOB (YYYY-MM-DD)")
    sid = st.text_input("Student ID")

    if st.button("Start Survey"):

        is_valid = True

        if not validate_name(name):
            st.error("Invalid name")
            is_valid = False
        if not validate_name(surname):
            st.error("Invalid surname")
            is_valid = False
        if not validate_dob(dob):
            st.error("Invalid DOB")
            is_valid = False
        if not sid.isdigit():
            st.error("Student ID must be digits")
            is_valid = False

        if is_valid:
            st.session_state.user = {
                "name": name,
                "surname": surname,
                "dob": dob,
                "student_id": sid
            }
            st.session_state.step = 2
            st.rerun()

# -------- STEP 2: QUESTIONS --------
elif st.session_state.step == 2:

    st.subheader("Step 2: Answer questions")

    total_score = 0
    answers = []

    for i in range(len(questions)):
        q = questions[i]

        choice = st.selectbox(
            f"Q{i+1}. {q['q']}",
            [opt[0] for opt in q["opts"]],
            key=f"q_{i}"
        )

        score = next(val for label, val in q["opts"] if label == choice)
        total_score += score

        answers.append({
            "q": q["q"],
            "a": choice,
            "score": score
        })

    if st.button("Submit Survey"):

        result = interpret_score(total_score)

        student_record.update({
            **st.session_state.user,
            "score": total_score,
            "result": result,
            "answers": answers,
            "version": version_float
        })

        filename = f"{st.session_state.user['student_id']}.json"

        if save_file(filename, student_record):
            st.success("Saved successfully!")
            st.write("Score:", total_score)
            st.write("Result:", result)

            st.download_button(
                "Download file",
                json.dumps(student_record, indent=2),
                file_name=filename
            )
        else:
            st.error("Error saving file")