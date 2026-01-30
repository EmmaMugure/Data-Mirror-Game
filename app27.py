import streamlit as st
import pandas as pd
from datetime import datetime
# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="The Data Mirror",
    page_icon="🪞",
    layout="centered"
)

# -----------------------------
# STYLING
# -----------------------------
st.markdown("""
<style>
.stButton>button {
    background-color:#ff6ec4;
    color:white;
    font-weight:bold;
    border-radius:8px;
}
.stRadio > div {
    margin-top: 5px;
}
.card {
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 10px;
    background: #f8f9fa;
    box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    max-width: 90vw;  /* ensures card fits mobile screens */
    word-wrap: break-word;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# WELCOME SCREEN
# -----------------------------
if "step" not in st.session_state:
    st.session_state.step = "welcome"
    st.session_state.score = 0
    st.session_state.q_num = 0

if st.session_state.step == "welcome":
    st.markdown("## 🪞 Welcome to The Data Mirror")
    st.markdown("A customer walks into your business. Based on their behavior… can you guess who they are?")
    st.markdown("*No data background needed, just your intuition!*")
   
name = st.text_input("Enter your name")


if st.button("Start Game"):
        st.session_state.step = "clusters"

# -----------------------------
# SHOW CLUSTERS (BEFORE QUESTIONS)
# -----------------------------
clusters_info = {
    "Elite Loyalist": "High income • High spending • High engagement\nYour VIP customers, loyal, active, premium.",
    "Value-Driven Explorer": "Moderate income • Active browsing • Smart spenders\nThey compare, research, and buy with intention.",
    "Dormant Observer": "Low engagement • Low spend • Long time inactive\nThey’ve drifted away but not lost forever.",
    "Emerging Spender": "Balanced profile • Growing engagement\nEarly-stage customers with strong potential."
}

if st.session_state.step == "clusters":
    st.markdown("## 🏆 Know the Customer Profiles")
    
    for name, desc in clusters_info.items():
        # Use container for each card to improve mobile rendering
        with st.container():
            st.markdown(
                f"""
                <div style="
                    border-radius: 12px;
                    padding: 15px;
                    margin-bottom: 10px;
                    background: #f8f9fa;
                    box-shadow: 0 4px 6px rgba(0,0,0,0.05);
                ">
                <b>{name}</b><br>{desc}
                </div>
                """,
                unsafe_allow_html=True
            )
    
    st.markdown("*You’ll use these profiles to answer the questions.*")
    
    # Use st.button normally
    if st.button("Start Questions"):
        st.session_state.step = "questions"


# -----------------------------
# QUESTIONS
# -----------------------------
questions = [
    {
        "text": "A customer earns well above average, shops frequently online and in-store, and hasn’t missed a product launch in months.",
        "answer": "Elite Loyalist"
    },
    {
        "text": "This customer browses the website often, compares prices, reads reviews, but only spends when there’s value.",
        "answer": "Value-Driven Explorer"
    },
    {
        "text": "Low income, minimal purchases, hasn’t interacted with the brand in over 3 months.",
        "answer": "Dormant Observer"
    },
    {
        "text": "Average income, moderate spending, shops occasionally but engagement is slowly increasing.",
        "answer": "Emerging Spender"
    },
    {
        "text": "Recently active, spending is growing, engagement is balanced across channels.",
        "answer": "Emerging Spender"
    }
]

feedback_correct = [

    " You’re reading customer behavior correctly."
]

feedback_wrong = " Close! Here’s what the data noticed…"

import random

if st.session_state.step == "questions":
    q_num = st.session_state.q_num

    if q_num < len(questions):
        q = questions[q_num]
        st.markdown(f"### Question {q_num + 1}")
        st.markdown(q["text"])

        # --- Initialize session helpers ---
        if "show_feedback" not in st.session_state:
            st.session_state.show_feedback = False

        if "shuffled_options" not in st.session_state:
            st.session_state.shuffled_options = {}

        # --- Shuffle options ONCE per question ---
        if q_num not in st.session_state.shuffled_options:
            options = list(clusters_info.keys())
            random.shuffle(options)
            st.session_state.shuffled_options[q_num] = options

        options = st.session_state.shuffled_options[q_num]

        choice = st.radio(
            "Choose the customer type:",
            options,
            index=None,          # 👈 removes default highlight
            key=f"q{q_num}"
        )

        if not st.session_state.show_feedback:
            if st.button("Submit Answer", key=f"submit{q_num}"):
                if choice is None:
                    st.warning("Please select an option before continuing ")
                else:
                    if choice == q["answer"]:
                        st.session_state.score += 1
                        st.session_state.feedback_type = "correct"
                    else:
                        st.session_state.feedback_type = "wrong"

                    st.session_state.show_feedback = True
                    st.rerun()

        else:
            if st.session_state.feedback_type == "correct":
                st.success("\n".join(feedback_correct))
            else:
                st.info("That’s not quite right and that’s okay ")
                st.markdown(f"🔍 **Correct Answer:** {q['answer']}")
                st.markdown(f"**Why:** {clusters_info[q['answer']]}")

            if st.button("Next Question"):
                st.session_state.q_num += 1
                st.session_state.show_feedback = False
                st.rerun()

    else:
        st.session_state.step = "results"
        st.rerun()



# -----------------------------
# FINAL SCORE & FLASHCARD
# -----------------------------
# -----------------------------
# FINAL SCORE & NEXT STEPS
# -----------------------------
# -----------------------------
# FINAL SCORE PAGE
# -----------------------------
if st.session_state.step == "results":
    st.markdown("## 🎯 Your Data Mirror Score")
    st.markdown(f"**Score: {st.session_state.score} / {len(questions)}**")

    if st.session_state.score == 5:
        st.markdown("**You think like a data scientist 🧠✨**")
    elif st.session_state.score >= 3:
        st.markdown("**Strong intuition. Data would sharpen it.**")
    else:
        st.markdown("**Exactly why data exists. Curiosity over shame **")

   # Save result to CSV
    data = {
    "Name": [name],  # 'name' is the variable from your welcome screen
    "Score": [st.session_state.score],
    "Timestamp": [datetime.now()]
    }

    df = pd.DataFrame(data)

# Append to CSV without headers (create if doesn't exist)
    df.to_csv("players.csv", mode="a", header=False, index=False)   

    
    # Button to go to fun facts
    if st.button("See Fun Data Science Facts"):
        st.session_state.step = "fun_facts"
        st.rerun()

# -----------------------------
# FUN FACTS PAGE
# -----------------------------
if st.session_state.step == "fun_facts":
    st.markdown("## 📚 Fun & Educational Data Science Facts")

    st.markdown("🧠 **Clustering doesn’t know labels**")
    st.markdown(
        "Algorithms like KMeans don’t understand words like VIP or Dormant. "
        "They only group patterns. Humans give meaning to the math."
    )

    st.markdown("📊 **Most real-world data is messy**")
    st.markdown(
        "Up to 80% of a data scientist’s time is spent cleaning and understanding data, "
        "not building models."
    )

    st.markdown("🔍 **Models don’t replace intuition**")
    st.markdown(
        "Data science exists to refine human judgment not erase it."
    )

    st.markdown("✨ Hope you enjoyed the game!")