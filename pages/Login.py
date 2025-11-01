import streamlit as st
from auth import login, signup, google_login_button
from db import init_db

if "_db_init" not in st.session_state:
    init_db()
    st.session_state["_db_init"] = True

st.set_page_config(page_title="Login | DataViz", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS
st.markdown(
    """
    <style>
    [data-testid="stSidebar"] {display: none !important;}
    [data-testid="stAppViewContainer"] {background: #000 !important;}
    [data-testid="stAppViewBlockContainer"] {background: #000 !important;}
    .block-container {background: #000 !important;}
    body, html { background: #000 !important; }
    .main-container { 
        background: #000;
        width: 100vw;
        height: 100vh;
        margin: 0;
        padding: 0;
    }
    .form-title {
        color: #FFD700;
        font-size: 1.8rem;
        font-weight: 800;
        margin-bottom: 10px;
        text-align: center;
    }
    .form-subtitle {
        color: white;
        font-size: 0.9rem;
        margin-bottom: 25px;
        text-align: center;
        opacity: 0.8;
    }
    /* Input box styling */
    .stTextInput > div > div > input {
        background-color: #222 !important;
        color: white !important;
        border: 1px solid #FFD700 !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
    }
    .stTextInput > div > div > input::placeholder {
        color: #bbb !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #FFD700 !important;
        box-shadow: 0 0 0 2px rgba(255,215,0,0.2) !important;
        background-color: #333 !important;
        color: white !important;
    }
    /* Input labels */
    label, .stTextInput label, .stPasswordInput label {
        color: white !important;
        font-weight: 500 !important;
    }
    /* Unified button styling (Login, Register, Google) */
    .stButton > button, .stFormSubmitButton > button {
        background: linear-gradient(90deg, #fff 0%, #FFD700 100%) !important;
        color: #000 !important;
        border: 1px solid #FFD700 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease-in-out;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 5px 15px rgba(255,215,0,0.3) !important;
    }
    /* Back to home button - top left */
    .back-link {
        background-color: #FFD700 !important;
        color: black !important;
        font-weight: 600 !important;
        text-decoration: none !important;
        position: fixed;
        top: 15px;
        left: 25px;
        z-index: 9999;
        padding: 8px 15px;
        border-radius: 8px;
    }
    .back-link:hover {
        background-color: #FFC300 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Back to home button (always visible top-left)
st.markdown('<a href="app.py" class="back-link">← Back to Home</a>', unsafe_allow_html=True)

# Create three columns
col1, col2, col3 = st.columns([4, 3, 3], gap="small")



with col1:
    st.markdown(
        """
        <div style="height: 100vh; display: flex; align-items: center; justify-content: center; background: #000; margin: 0; padding: 0;">
            <iframe src='https://my.spline.design/genkubgreetingrobot-Mw8jBOwuR2kNKICIZ4lLZRyl/' frameborder='0' width='100%' height='500px'></iframe>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown('<div class="form-title">Welcome Back</div>', unsafe_allow_html=True)
    st.markdown('<div class="form-subtitle">Login to access your DataViz account</div>', unsafe_allow_html=True)
    
    with st.form("login_form"):
        email = st.text_input("Email", placeholder="Enter your email", key="login_email")
        password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")
        
        if st.form_submit_button("Login", use_container_width=True):
            if email and password:
                ok, err = login(email, password)
                if ok:
                    st.success("Logged in successfully!")
                    st.switch_page("app.py")
                else:
                    st.error(err or "Login failed")
            else:
                st.error("Please fill in all fields")

    if st.button("Sign in with Google", use_container_width=True, key="google_login"):
        google_login_button()

with col3:
    st.markdown('<div class="form-title">New User?</div>', unsafe_allow_html=True)
    st.markdown('<div class="form-subtitle">Create your DataViz account</div>', unsafe_allow_html=True)
    
    with st.form("signup_form"):
        email2 = st.text_input("Email", placeholder="Enter your email", key="signup_email")
        name2 = st.text_input("Name", placeholder="Enter your name", key="signup_name")
        pwd2 = st.text_input("Password", type="password", placeholder="Create password", key="signup_pwd")
        
        if st.form_submit_button("Register", use_container_width=True):
            if email2 and name2 and pwd2:
                ok, err = signup(email2, name2, pwd2)
                if ok:
                    st.success("Account created successfully! Please login.")
                    # Auto-login after successful registration
                    login_ok, login_err = login(email2, pwd2)
                    if login_ok:
                        st.success("Auto-logged in! Redirecting...")
                        st.switch_page("app.py")
                else:
                    st.error(err or "Registration failed")
            else:
                st.error("Please fill in all fields")
