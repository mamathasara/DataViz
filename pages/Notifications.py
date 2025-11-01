import streamlit as st
from ui import require_login_guard, render_top_bar
from db import list_notifications, mark_notifications_read

require_login_guard()
render_top_bar(st.session_state.get("auth_user_name", "User"))

st.subheader("Notifications")
user_id = int(st.session_state.get("auth_user_id"))

if st.button("Mark all as read"):
	mark_notifications_read(user_id)
	st.toast("All read")

for n in list_notifications(user_id):
	prefix = "✅" if n["is_read"] else "🆕"
	st.write(f"{prefix} {n['message']} — {n['created_at']}")



