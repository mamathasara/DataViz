import os
import sqlite3
import streamlit as st
from ui import require_login_guard
from db import add_media_post, list_media_posts, toggle_like, add_comment, list_comments

# ------------------------------
# DB Helpers (local to this page)
# ------------------------------
DB_PATH = "data/dataviz.db"

def update_media_post(post_id: int, new_title: str, new_desc: str):
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    cur = conn.cursor()
    cur.execute(
        "UPDATE media_posts SET title=?, description=? WHERE id=?",
        (new_title, new_desc, post_id),
    )
    conn.commit()
    conn.close()

def delete_media_post(post_id: int):
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    cur = conn.cursor()
    cur.execute("DELETE FROM media_posts WHERE id=?", (post_id,))
    conn.commit()
    conn.close()

# ------------------------------
# Page Config + Theme
# ------------------------------
st.set_page_config(page_title="Media Hub", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
    /* Global Background */
    body, .main, .block-container {
        background-color: #000 !important;
        color: #fff !important;
    }
    [data-testid="stSidebar"] {display: none;}
    #MainMenu, header, footer {visibility: hidden;}

    /* Cards */
    .post-card {
        background:#111; 
        border:1px solid #333; 
        border-radius:14px; 
        padding:18px; 
        margin-bottom:28px; 
        box-shadow:0 0 10px rgba(0,0,0,0.6);
    }
    .my-post {
        border:2px solid #FFD700 !important; 
        box-shadow:0 0 15px rgba(255,215,0,0.4) !important;
    }

    /* Headings */
    h1, h2, h3, h4 {
        color: #FFD700 !important;
    }

    /* Buttons */
    .stButton>button {
        background-color: #FFD700 !important;
        color: black !important;
        border-radius: 8px;
        padding: 0.4rem 1rem;
        font-weight: bold;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        box-shadow:0 0 12px rgba(255,215,0,0.8);
    }

    /* Inputs */
    .stTextInput>div>div>input, textarea {
        background-color: #111 !important;
        color: white !important;
        border: 1px solid #FFD700 !important;
        border-radius: 6px;
    }

    /* Comment Box */
    .comment-box {
        background:#222; 
        border-radius:8px; 
        padding:8px 12px; 
        margin-top:6px;
        font-size:14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------
# Auth & Top Bar
# ------------------------------
require_login_guard()
user_id = int(st.session_state.get("auth_user_id"))
user_name = st.session_state.get("auth_user_name", "User")


st.markdown("## 🎨 Media Hub – Share & Explore Dashboards")

# ------------------------------
# Create New Post
# ------------------------------
with st.expander("➕ Create a New Post"):
    with st.form("new_post_form", clear_on_submit=True):
        title = st.text_input("Title")
        desc = st.text_area("Description")
        media_type = st.radio("Type", ["image", "pdf", "link"], horizontal=True)
        media_path = None

        if media_type in ("image", "pdf"):
            file = st.file_uploader("Upload file", type=["png", "jpg", "jpeg", "pdf"])
            if file:
                save_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
                os.makedirs(save_dir, exist_ok=True)
                path = os.path.join(save_dir, file.name)
                with open(path, "wb") as f:
                    f.write(file.getvalue())
                media_path = path
        else:
            media_path = st.text_input("Dashboard link (PowerBI, Tableau, etc.)")

        submitted = st.form_submit_button("📤 Publish")
        if submitted and title and media_path:
            add_media_post(user_id, title, desc, media_type, media_path)
            st.success("✅ Post published successfully!")
            st.rerun()

st.divider()

# ------------------------------
# Feed Tabs
# ------------------------------
tab_all, tab_my = st.tabs(["🌍 All Posts", "⭐ My Posts"])
posts = list_media_posts()

if not posts:
    st.info("📭 No posts yet. Be the first to share!")
else:
    def render_post(post, tab_prefix):
        is_my_post = post.get("author_name") == user_name
        card_class = "post-card my-post" if is_my_post else "post-card"

        # Card Header
        st.markdown(
            f"""
            <div class="{card_class}">
                <h4 style="margin:0;">{post['title']}</h4>
                <p style="margin:0; font-size:13px; color:#bbb;">👤 {post['author_name']}</p>
                <p style="margin-top:6px; color:#ddd;">{post.get("description") or ""}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Media Preview
        if post["media_type"] == "image":
            st.image(post["media_path"], use_column_width=True)
        elif post["media_type"] == "pdf":
            st.components.v1.iframe(post["media_path"], height=500)
        else:
            st.link_button("🔗 Open Dashboard", post["media_path"])  # type: ignore

        # --- Actions Row 1 (Like + Comment + Send) ---
        col1, col2, col3 = st.columns([1, 5, 1])

        with col1:
            likes = post.get("likes", 0)
            if st.button(f"👍 {likes}", key=f"{tab_prefix}-like-{post['id']}"):
                toggle_like(user_id, int(post["id"]))
                st.rerun()

        with col2:
            comment_text = st.text_input(
                "💬 Write a comment",
                key=f"{tab_prefix}-c-{post['id']}",
                placeholder="Write your thoughts...",
                label_visibility="collapsed",
            )

        with col3:
            if st.button("Send", key=f"{tab_prefix}-send-{post['id']}") and comment_text.strip():
                add_comment(user_id, int(post["id"]), comment_text.strip())
                st.rerun()

        # --- Actions Row 2 (Edit/Delete only for own posts) ---
        if is_my_post:
            col4, col5 = st.columns([1, 1])
            with col4:
                if st.button("✏️ Edit", key=f"{tab_prefix}-edit-{post['id']}"):
                    with st.form(f"{tab_prefix}-edit_form_{post['id']}", clear_on_submit=True):
                        new_title = st.text_input("Title", post['title'])
                        new_desc = st.text_area("Description", post.get("description") or "")
                        save = st.form_submit_button("💾 Save")
                        if save:
                            update_media_post(int(post["id"]), new_title, new_desc)
                            st.success("✅ Post updated")
                            st.rerun()
            with col5:
                if st.button("🗑️ Delete", key=f"{tab_prefix}-del-{post['id']}"):
                    delete_media_post(int(post["id"]))
                    st.warning("❌ Post deleted")
                    st.rerun()

        # --- Comments List ---
        comments = list_comments(int(post["id"]))
        if comments:
            st.markdown("**💬 Comments:**")
            for c in comments:
                st.markdown(
                    f"<div class='comment-box'><b>{c['author_name']}</b>: {c['content']}</div>",
                    unsafe_allow_html=True,
                )

        st.divider()

    # -------- All Posts --------
    with tab_all:
        for post in posts:
            render_post(post, tab_prefix="all")

    # -------- My Posts --------
    with tab_my:
        my_posts = [p for p in posts if p.get("author_name") == user_name]
        if not my_posts:
            st.info("📭 You haven't posted anything yet.")
        else:
            for post in my_posts:
                render_post(post, tab_prefix="my")


