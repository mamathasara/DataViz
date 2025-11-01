import sqlite3
import streamlit as st
from ui import require_login_guard
from db import add_feedback

DB_PATH = "data/dataviz.db"

# ------------------------------
# Helper: Fetch recent feedback
# ------------------------------
def list_feedback(limit: int = 5):
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    cur = conn.cursor()
    try:
        cur.execute(
            """
            SELECT f.id, u.name, f.rating, f.message, f.created_at
            FROM feedback f
            JOIN users u ON f.user_id = u.id
            ORDER BY f.created_at DESC
            LIMIT ?
            """,
            (limit,),
        )
    except sqlite3.OperationalError:
        # fallback if no users table join possible
        cur.execute(
            """
            SELECT f.id, f.user_id, f.rating, f.message, f.created_at
            FROM feedback f
            ORDER BY f.created_at DESC
            LIMIT ?
            """,
            (limit,),
        )
    rows = cur.fetchall()
    conn.close()
    return rows


# ------------------------------
# Feedback Page
# ------------------------------
def render_feedback_page():
    """Render the Feedback page"""
    require_login_guard()
    user_id = int(st.session_state.get("auth_user_id"))
    user_name = st.session_state.get("auth_user_name", "User")

    # 🔥 Remove Streamlit default sidebar/header/footer
    st.set_page_config(layout="wide", initial_sidebar_state="collapsed")
    st.markdown(
        """
        <style>
            [data-testid="stSidebar"] {display: none;}
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            
            body, .stApp {
                background-color: #000 !important;
                color: white !important;
            }
            h1, h2, h3, h4, h5 {
                color: #FFD700 !important;
                text-shadow: 0 0 6px #FFD700;
            }
            .stButton>button, form button[type="submit"] {
                background: linear-gradient(135deg, #FFD700, #FFA500) !important;
                color: black !important;  
                border-radius: 8px !important;
                font-weight: bold !important;
                padding: 6px 16px !important;
                border: none !important;
            }
            .feedback-card {
                background: #111;
                border: 1px solid #333;
                border-radius: 10px;
                padding: 12px;
                margin-top: 10px;
            }
            /* ⭐ Make stars closer */
            div[data-testid="stHorizontalBlock"] > div {
                padding-right: 4px !important;
                padding-left: 4px !important;
            }
            iframe {
                border-radius: 12px;
                box-shadow: 0 0 12px rgba(255,215,0,0.4);
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Split screen: left = 3D visual, right = feedback UI
    left_col, right_col = st.columns([1, 1.2])  # adjust ratio if needed

    # ---------------- Left: 3D Interactive Visual ----------------
    with left_col:
        st.markdown(
            """
            <iframe src='https://my.spline.design/3dinteractivefeedbackprototype-gEifEBAYVsw2P7za69UAdBG4/' 
                    frameborder='0' width='100%' height='600'></iframe>
            """,
            unsafe_allow_html=True,
        )

    # ---------------- Right: Feedback ----------------
    with right_col:
        st.markdown("## 💬 Feedback")
        st.write("We value your feedback! Help us improve DataViz by sharing your experience.")

        # Rating stars
        if "feedback_rating" not in st.session_state:
            st.session_state.feedback_rating = 0

        st.markdown("**Overall Rating:**")
        rating_cols = st.columns(5, gap="small")
        for i in range(1, 6):
            with rating_cols[i - 1]:
                star_color = "⭐" if st.session_state.feedback_rating >= i else "☆"
                if st.button(star_color, key=f"star{i}"):
                    st.session_state.feedback_rating = i
                    st.rerun()

        if st.session_state.feedback_rating > 0:
            stars = "⭐" * st.session_state.feedback_rating
            st.markdown(
                f"**Selected Rating:** <span style='color:#FFD700;'>{stars}</span> "
                f"({st.session_state.feedback_rating}/5)",
                unsafe_allow_html=True,
            )

        # Feedback form
        with st.form("feedback_form"):
            feedback_text = st.text_area(
                "Your Feedback",
                placeholder="Tell us what you think about DataViz, what features you'd like to see, or report any issues...",
                height=150,
            )
            submitted = st.form_submit_button("💾➤")
            if submitted:
                if feedback_text and st.session_state.feedback_rating > 0:
                    add_feedback(user_id, st.session_state.feedback_rating, feedback_text)
                    st.success("✅ Thank you for your feedback!")
                    st.session_state.feedback_rating = 0
                else:
                    st.error("⚠️ Please select a rating and enter feedback before submitting.")

        # Recent feedback
        st.markdown("### 📝 Recent Feedback")
        rows = list_feedback()
        if not rows:
            st.info("📭 No feedback yet. Be the first!")
        else:
            for fb in rows:
                author = fb[1] if isinstance(fb[1], str) else f"User {fb[1]}"
                st.markdown(
                    f"""
                    <div class="feedback-card">
                        <b style="color:#FFD700;">{author}</b> rated 
                        <span style="color:#FFD700;">{'⭐' * fb[2]}</span><br>
                        <span style="color:#888; font-size:12px;">{fb[4]}</span><br>
                        <i style="color:#ddd;">{fb[3] or ''}</i>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# ------------------------------
# Auto-run page
# ------------------------------
render_feedback_page()
