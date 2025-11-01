import streamlit as st
from auth import logout
from db import init_db
from pages.AI_Chatbot import chatbot_ui

# ---------------- Page config (must come first!) ----------------
st.set_page_config(page_title="Home | DataViz", layout="wide", initial_sidebar_state="collapsed")

# ---------------- Authentication ----------------
if not st.session_state.get("authenticated"):
    st.switch_page("pages/Login.py")

# ---------------- Initialize DB ----------------
if "_db_init" not in st.session_state:
    init_db()
    st.session_state["_db_init"] = True

# ---------------- Custom CSS ----------------
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {display: none !important;}

    body, html, .main, .block-container, [data-testid="stAppViewContainer"] {
        background: #000 !important;
    }
    .main .block-container {
        padding:20px !important;
        margin: 20px !important;
        max-width: 100% !important;
    }

    /* Top header */
    .top-header-custom {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 30px;
        margin-top: 0px;
        margin-left: 40px;
        background: linear-gradient(135deg, #111 0%, #222 100%);
        border: 2px solid #FFD700;
        border-radius: 15px;
    }
    .top-header-custom h1 {
        color: #FFD700;
        font-size: 6rem;
        font-weight: 800;
        margin-left: 40px;
        margin-top: 0px;

        text-shadow: 0 0 10px #FFD700;
    }
    .header-cta {
        display: flex;
        flex-direction: row;
        gap: 15px;
    }
    .header-cta button {
        padding: 12px 22px;
        border-radius: 10px;
        background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
        color: #000;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(255,215,0,0.3);
        border: none;
        cursor: pointer;
    }
    .header-cta button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(255,215,0,0.5);
    }
    /* Make header buttons smaller & inline */
   div[data-testid="column"] .stButton > button {
    padding: 8px 16px !important;
    margin-top: 35px;
    font-size: 1rem !important;
    min-height: auto !important;
    height: auto !important;
    border-radius: 10px !important;
    }

    /* Welcome + navigation + features */
    .home-container {background: #000; padding: 20px; margin: 0;}
    .welcome-section {text-align: center; margin: 0; padding: 20px; background: linear-gradient(135deg, #111 0%, #222 100%); border-radius: 15px; border: 2px solid #FFD700;}
    .welcome-title {font-size: 2.5rem; color: #FFD700; font-weight: 800; margin-bottom: 10px;margin-left:10px; text-shadow: 0 0 10px #FFD700;}
    .welcome-subtitle {font-size: 1.2rem; color: #fff; margin-bottom: 20px; opacity: 0.9;}
    .app-description {font-size: 1rem; color: #ccc; line-height: 1.6; max-width: 800px; margin: 0 auto;}
    .navigation-buttons {display: grid; grid-template-columns: repeat(5, 1fr); gap: 15px; margin-top:10px; padding: 0 10px;}
    .stButton > button {background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%) !important; color: #000 !important; border: none !important; border-radius: 15px !important; padding: 30px 20px !important; font-weight: 600 !important; font-size: 1.1rem !important; transition: all 0.3s ease !important; height: auto !important; min-height: 120px !important; display: flex !important; flex-direction: column !important; align-items: center !important; justify-content: center !important; gap: 10px !important; white-space: pre-line !important;}
    .stButton > button:hover {transform: translateY(-5px) !important; box-shadow: 0 8px 25px rgba(255,215,0,0.5) !important; color: #000 !important;}
    .features-section {margin-top: 20px; padding: 20px; background: linear-gradient(135deg, #111 0%, #222 100%); border-radius: 15px; border: 2px solid #333;}
    .features-title {font-size: 2rem; color: #FFD700; text-align: center; margin-bottom: 30px; font-weight: 700;}
    .features-grid {display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px;}
    .feature-card {background: linear-gradient(135deg, #222 0%, #333 100%); padding: 25px; border-radius: 12px; border-left: 4px solid #FFD700; color: #fff;}
    .feature-title {font-size: 1.3rem; color: #FFD700; font-weight: 600; margin-bottom: 10px;}
    .feature-desc {color: #ccc; line-height: 1.5;}
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- Top header ----------------
col1, col2 = st.columns([6,2])
with col1:
    st.markdown("<h1 style='color:#FFD700; margin-top:10px;font-size: 5rem;'>DataViz</h1>", unsafe_allow_html=True)
with col2:
    c1, c2 = st.columns([1,1])
    with c1:
        if st.button("👤Profile", use_container_width=True):
            st.switch_page("pages/Profile.py")
    with c2:
        if st.button("🚪Logout", use_container_width=True):
            logout()
            st.session_state.clear()
            st.switch_page("pages/Login.py")

# ---------------- Home page content ----------------
username = st.session_state.get("auth_user_name", "User")
st.markdown('<div class="home-container">', unsafe_allow_html=True)

# Welcome section
st.markdown(
    f"""
    <div class="welcome-section">
        <div class="welcome-title">Welcome, {username}! 👋</div>
        <div class="welcome-subtitle">Your Data Visualization Journey Starts Here</div>
        <div class="app-description">
            DataViz is your comprehensive platform for data analysis, visualization, and insights. 
            Upload your datasets, create stunning visualizations, share your work with the community, 
            and leverage AI-powered analytics to unlock the hidden stories in your data.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- Navigation buttons ----------------
st.markdown('<div class="navigation-buttons">', unsafe_allow_html=True)

cols = st.columns(5)

with cols[0]:
    if st.button("📊\n\nDashboard", key="nav_dashboard", use_container_width=True):
        st.switch_page("pages/Dashboard.py")

with cols[1]:
    if st.button("🔍\n\nDataLens", key="nav_datalens", use_container_width=True):
        st.switch_page("pages/DataLens.py")

with cols[2]:
    if st.button("📱\n\nMedia", key="nav_media", use_container_width=True):
        st.switch_page("pages/Media.py")

with cols[3]:
    if st.button("🎮\n\nGames", key="nav_games", use_container_width=True):
        st.switch_page("pages/Game.py")

with cols[4]:
    if st.button("💬\n\nFeedback", key="nav_feedback", use_container_width=True):
        st.switch_page("pages/Feedback.py")

st.markdown('</div>', unsafe_allow_html=True)


# Features section
st.markdown(
    """
    <div class="features-section">
        <div class="features-title">🚀 Key Features</div>
        <div class="features-grid">
            <div class="feature-card">
                <div class="feature-title">📊 Advanced Analytics</div>
                <div class="feature-desc">Upload CSV/Excel files and get instant statistical analysis, data profiling, and automated insights using advanced algorithms.</div>
            </div>
            <div class="feature-card">
                <div class="feature-title">🎨 Interactive Visualizations</div>
                <div class="feature-desc">Create stunning charts, graphs, and interactive dashboards with our powerful visualization tools and templates.</div>
            </div>
            <div class="feature-card">
                <div class="feature-title">🤖 AI-Powered Insights</div>
                <div class="feature-desc">Leverage OpenAI integration to get intelligent recommendations, pattern recognition, and automated data storytelling.</div>
            </div>
            <div class="feature-card">
                <div class="feature-title">👥 Community Sharing</div>
                <div class="feature-desc">Share your visualizations, get feedback, and discover amazing data stories from the DataViz community.</div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

chatbot_ui()
