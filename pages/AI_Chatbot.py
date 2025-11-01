import streamlit as st
import requests
import os

API_KEY = os.getenv("OPENAI_API_KEY", "Your-OpenAI-API-Key-Here")

def ask_openai(question):
    try:
        resp = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant for data visualization."},
                    {"role": "user", "content": question},
                ],
            },
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"⚠️ Error: {e}"

def chatbot_ui():
    # --- Custom CSS ---
    st.markdown(
        """
        <style>
        .assistant-header {
            font-size: 1.5rem;
            font-weight: bold;
            color: #FFD700;
            margin-bottom: 10px;
        }
        .answer-box {
            background: #222;
            color: #fff;
            padding: 12px;
            border-radius: 10px;
            margin-top: 12px;
            border-left: 4px solid #FFD700;
        }
        .stTextInput>div>div>input {
            background: #222 !important;
            color: white !important;
            border: 1px solid #FFD700 !important;
            border-radius: 8px !important;
        }
        /* Force placeholder text to appear white */
        .stTextInput input::placeholder {
            color: white !important;
            opacity: 0.5!important;
        }
        .stButton>button {
            background: linear-gradient(135deg, #FFD700, #FFA500) !important;
            color: black !important;
            font-weight: bold !important;
            border-radius: 6px !important;
            padding: 6px 12px !important;
            margin-left: 10px !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # --- Header ---
    st.markdown('<div class="assistant-header">🤖 AI Assistant</div>', unsafe_allow_html=True)

    if "ai_answer" not in st.session_state:
        st.session_state.ai_answer = ""

    # Input + Buttons
    with st.form("ask_form"):
        cols = st.columns([6,1,1], gap="small")  # minimal spacing
        question = cols[0].text_input(
            "Ask me anything about your data or visualizations:",
            placeholder="Hi 👋, Type whatever query you have....here",
            label_visibility="collapsed"
        )
        ask_btn = cols[1].form_submit_button("Ask📤")
        clear_btn = cols[2].form_submit_button("Clear❌")

        if ask_btn and question:
            with st.spinner("AI is thinking..."):
                st.session_state.ai_answer = ask_openai(question)

        if clear_btn:
            st.session_state.ai_answer = ""

    # Answer
    if st.session_state.ai_answer:
        st.markdown(f'<div class="answer-box">{st.session_state.ai_answer}</div>', unsafe_allow_html=True)
