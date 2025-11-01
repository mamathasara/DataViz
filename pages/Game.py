import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import random

# ---------------- Page Config ----------------
st.set_page_config(page_title="Games | DataViz", layout="wide", initial_sidebar_state="collapsed")

# ---------------- Hide Sidebar + Styles ----------------
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {display: none !important;}
    body, html, .main, .block-container, [data-testid="stAppViewContainer"] {
        background: #000 !important;
    }
    .main .block-container {padding:20px !important; max-width: 100% !important;}
    h1, h2, h3, h4, h5, p, label {color: #FFD700 !important;}

    /* Quiz card */
    .quiz-card {
       
        padding: 20px;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    /* Buttons */
    div.stButton > button {
        background: #FFD700 !important;
        color: #000 !important;
        font-weight: 800 !important;
        font-size: 1rem !important;
        border-radius: 8px !important;
        padding: 10px 20px !important;
        margin-top: 15px;
        border: none !important;
    }
    div.stButton > button:hover {
        background: #FFA500 !important;
        color: #000 !important;
        transform: scale(1.05);
    }

    /* Level result card */
    .level-card {
        text-align: center;
        background: #111;
        border: 2px solid #FFD700;
        border-radius: 15px;
        padding: 30px;
        margin-top: 40px;
        box-shadow: 0 0 20px rgba(255,215,0,0.5);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- Init State ----------------
if "level" not in st.session_state:
    st.session_state.level = 1
if "question" not in st.session_state:
    st.session_state.question = 1
if "score" not in st.session_state:
    st.session_state.score = 0
if "current_question" not in st.session_state:
    st.session_state.current_question = None


# ---------------- Question Generator ----------------
def generate_question(level):
    scenario = random.choice(["correlation", "imbalance", "trend", "outlier", "distribution"])

    if scenario == "correlation":
        x = np.linspace(0, 10, 50)
        y = x * (level+1) + np.random.normal(0, 3, 50)
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.scatter(x, y, color="gold")
        ax.set_facecolor("#000"); fig.patch.set_facecolor("#000")
        ax.tick_params(colors="white"); ax.set_title("Dataset", color="white", fontsize=10)
        return fig, ["X and Y are correlated", "Category imbalance", "Random noise"], "X and Y are correlated"

    elif scenario == "imbalance":
        categories = ["A"] * (80-level*5) + ["B"] * (15+level*3) + ["C"] * 5
        df = pd.DataFrame({"Category": categories})
        fig, ax = plt.subplots(figsize=(5, 3))
        df["Category"].value_counts().plot(kind="bar", color="gold", ax=ax)
        ax.set_facecolor("#000"); fig.patch.set_facecolor("#000")
        ax.tick_params(colors="white"); ax.set_title("Dataset", color="white", fontsize=10)
        return fig, ["Balanced categories", "Category imbalance", "All equal"], "Category imbalance"

    elif scenario == "trend":
        t = np.arange(0, 24)
        y = np.sin(t/(4-level)) * 10 + 50
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot(t, y, marker="o", color="gold")
        ax.set_facecolor("#000"); fig.patch.set_facecolor("#000")
        ax.tick_params(colors="white"); ax.set_title("Dataset", color="white", fontsize=10)
        return fig, ["Strong seasonal trend", "Flat line", "Noisy data"], "Strong seasonal trend"

    elif scenario == "outlier":
        data = np.random.normal(50, 5, 50).tolist()
        data.append(100)
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.boxplot(data, patch_artist=True, boxprops=dict(facecolor="gold"))
        ax.set_facecolor("#000"); fig.patch.set_facecolor("#000")
        ax.tick_params(colors="white"); ax.set_title("Dataset", color="white", fontsize=10)
        return fig, ["Outliers exist", "Perfectly normal", "Symmetric data"], "Outliers exist"

    else:  # distribution
        data = np.random.normal(0, 1, 1000) if level == 1 else np.random.exponential(1, 1000)
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.hist(data, bins=20, color="gold", alpha=0.7)
        ax.set_facecolor("#000"); fig.patch.set_facecolor("#000")
        ax.tick_params(colors="white"); ax.set_title("Dataset", color="white", fontsize=10)
        return fig, ["Normal distribution", "Skewed distribution", "Flat distribution"], \
               ("Normal distribution" if level == 1 else "Skewed distribution")


# ---------------- Game Flow ----------------
st.title("🧩 Data Detective")

# End of Game
if st.session_state.level > 3:
    st.balloons()
    st.markdown(
        f"""
        <div class="level-card">
            <h2>🏆 Game Over!</h2>
            <h3>Your Final Score: {st.session_state.score} / 15</h3>
        </div>
        """, unsafe_allow_html=True
    )
    if st.button("🔄"):
        st.session_state.level, st.session_state.question, st.session_state.score = 1, 1, 0
        st.session_state.current_question = None
        st.rerun()
    st.stop()

# End of a Level
if st.session_state.question > 5:
    st.balloons()
    st.markdown(
        f"""
        <div class="level-card">
            <h2>🎉 Level {st.session_state.level} Complete!</h2>
            <h3>Score so far: {st.session_state.score}</h3>
        </div>
        """, unsafe_allow_html=True
    )
    if st.button("➡️ "):
        st.session_state.level += 1
        st.session_state.question = 1
        st.session_state.current_question = None
        st.rerun()
    st.stop()

# Load or Generate Question
if st.session_state.current_question is None:
    st.session_state.current_question = generate_question(st.session_state.level)

fig, options, correct_answer = st.session_state.current_question

# Current Question
st.subheader(f"Level {st.session_state.level} — Question {st.session_state.question}/5")

col1, col2 = st.columns([1,1], vertical_alignment="center")

with col1:
    st.pyplot(fig, use_container_width=True)

with col2:
    st.markdown('<div class="quiz-card">', unsafe_allow_html=True)
    st.write("❓ What’s the hidden insight?")
    choice = st.radio("Pick one:", options, index=None, key=f"q_{st.session_state.level}_{st.session_state.question}")

    if st.button("✅⏩"):
        if choice == correct_answer:
            st.session_state.score += 1
            st.success("✅ Correct!")
        else:
            st.error(f"❌ Wrong. Correct: {correct_answer}")

        # Move to next question
        st.session_state.question += 1
        st.session_state.current_question = None
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# Live Score
st.markdown(f"### ⭐ Score: {st.session_state.score}") 