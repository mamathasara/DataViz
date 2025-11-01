import os
import streamlit as st
from ui import require_login_guard
from db import list_datasets, list_media_posts

require_login_guard()
user_name = st.session_state.get("auth_user_name", "User")
user_id = int(st.session_state.get("auth_user_id"))


# -------------------------
# Custom CSS
# -------------------------
st.markdown(
    """
    <style>
    /* Hide sidebar completely */
    [data-testid="stSidebar"] {
        display: none !important;
    }
    
    /* Hide the "hamburger" menu */
    [data-testid="stToolbar"] {
        display: none !important;
    }
    body, .stApp {
        background-color: #000 !important;
    }

    h2, h3, h4 {
        color: #FFD700 !important;
        text-shadow: 0 0 8px #FFD700;
        font-weight: 800;
    }

    /* Profile Card */
    .profile-card {
        background: linear-gradient(145deg, #111, #000);
        border: 1px solid #333;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 0 12px rgba(255, 215, 0, 0.2);
    }

    .profile-card h2 {
        margin-bottom: 10px;
    }

    .profile-info {
        font-size: 1.1rem;
        color: #ddd;
    }

    /* Lists */
    .data-list, .upload-list {
        list-style-type: none;
        padding-left: 0;
    }

    .data-list li, .upload-list li {
        background: #111;
        margin: 6px 0;
        padding: 10px 15px;
        border-radius: 8px;
        border: 1px solid #333;
        color: #fff;
        transition: all 0.2s ease;
    }

    .data-list li:hover, .upload-list li:hover {
        background: #FFD700;
        color: #000;
        transform: translateX(4px);
    }

    /* Iframe styling */
    .spline-frame {
        width: 100%;
        height: 600px;
        border: none;
        border-radius: 12px;
        box-shadow: 0 0 12px rgba(255, 215, 0, 0.3);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------
# Layout: Two Columns
# -------------------------
col1, col2 = st.columns([2, 3])

# Left: Profile Info
with col1:
    st.markdown(
        f"""
        <div class="profile-card">
            <h2>👤 Profile</h2>
            <div class="profile-info">
                <b>Name:</b> {user_name}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Saved Datasets
    datasets = list_datasets(user_id)
    st.markdown("<h3>📂 Saved Datasets</h3>", unsafe_allow_html=True)
    if not datasets:
        st.info("No saved datasets yet.")
    else:
        st.markdown("<ul class='data-list'>", unsafe_allow_html=True)
        for d in datasets:
            st.markdown(
                f"<li>📊 <b>{d['name']}</b> — <i>{d['created_at']}</i></li>",
                unsafe_allow_html=True,
            )
        st.markdown("</ul>", unsafe_allow_html=True)

    # My Uploads
    uploads = [p for p in list_media_posts() if int(p["user_id"]) == user_id]
    st.markdown("<h3>📤 My Uploads</h3>", unsafe_allow_html=True)
    if not uploads:
        st.info("No uploads yet.")
    else:
        st.markdown("<ul class='upload-list'>", unsafe_allow_html=True)
        for p in uploads:
            st.markdown(
                f"<li>🎥 <b>{p['title']}</b> — <i>{p['media_type']}</i></li>",
                unsafe_allow_html=True,
            )
        st.markdown("</ul>", unsafe_allow_html=True)

# Right: Spline Visual (new scene)
with col2:
    st.markdown(
        """
        <iframe class="spline-frame" 
            src="https://my.spline.design/roomgirlworkingcopycopycopy-CBL0JV9sSYPtJU4oMupJwGmy/"
            allowfullscreen>
        </iframe>
        """,
        unsafe_allow_html=True,
    )


