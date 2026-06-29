from speech_to_text import record_answer
from evaluator import evaluate_answer
import streamlit as st
import random
from questions import (
    HR_QUESTIONS,
    AI_ML_QUESTIONS,
    PYTHON_QUESTIONS,
    DBMS_QUESTIONS
)
st.set_page_config(
    page_title="Interview Practice App",
    page_icon="🎯",
    layout="centered"
)
if "question" not in st.session_state:
    st.session_state["question"] = ""
if "ideal_answer" not in st.session_state:
    st.session_state["ideal_answer"] = ""
if "answer" not in st.session_state:
    st.session_state["answer"] = ""
if "score" not in st.session_state:
    st.session_state["score"] = None
if "feedback" not in st.session_state:
    st.session_state["feedback"] = ""
st.title("🎯 AI Interview Coach")
st.write(
    "Welcome to the Interview Practice App! "
    "Select a category below to get started."
)
category = st.selectbox(
    "Select a Category",
    ["HR", "AI/ML", "PYTHON", "DBMS", "MIX"]
)
if st.button("Generate Question"):
    if category == "HR":
        selected_question = random.choice(HR_QUESTIONS)
    elif category == "AI/ML":
        selected_question = random.choice(AI_ML_QUESTIONS)
    elif category == "PYTHON":
        selected_question = random.choice(PYTHON_QUESTIONS)
    elif category == "DBMS":
        selected_question = random.choice(DBMS_QUESTIONS)
    else:
        all_questions = (
            HR_QUESTIONS
            + AI_ML_QUESTIONS
            + PYTHON_QUESTIONS
            + DBMS_QUESTIONS
        )
        selected_question = random.choice(all_questions)
    st.session_state["question"] = selected_question["question"]
    st.session_state["ideal_answer"] = selected_question["ideal_answer"]
    st.session_state["answer"] = ""
    st.session_state["score"] = None
    st.session_state["feedback"] = ""
if st.session_state["question"]:
    st.subheader("Interview Question")
    st.info(st.session_state["question"])
    if st.button("🎤 Record Your Answer"):
        with st.spinner("🎤 Listening... Please Speak"):
            answer = record_answer()
        st.session_state["answer"] = answer
        result = evaluate_answer( st.session_state["ideal_answer"],st.session_state["answer"])
        st.session_state["score"] = result["score"]
        st.session_state["feedback"] = result["feedback"]
if st.session_state["answer"]:

    st.subheader("Recognized Answer")

    st.success(st.session_state["answer"])
if st.session_state["score"] is not None:
    st.subheader("Evaluation")
    st.metric("Score",f"{st.session_state['score']}/100")
    st.info(st.session_state["feedback"])