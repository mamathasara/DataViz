import bcrypt
from typing import Optional, Tuple
import streamlit as st

import db


def hash_password(password: str) -> str:
	return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
	try:
		return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
	except Exception:
		return False


def signup(email: str, name: str, password: str) -> Tuple[bool, Optional[str]]:
	if not email or not name or not password:
		return False, "Please provide all fields."
	if db.get_user_by_email(email):
		return False, "Email already registered."
	ok, err = db.create_user(email=email, name=name, password_hash=hash_password(password))
	return ok, err


def login(email: str, password: str) -> Tuple[bool, Optional[str]]:
	user = db.get_user_by_email(email)
	if not user or not verify_password(password, user["password_hash"]):
		return False, "Invalid credentials."
	st.session_state["auth_user_id"] = user["id"]
	st.session_state["auth_user_name"] = user["name"]
	st.session_state["authenticated"] = True
	return True, None


def logout() -> None:
	for key in ["authenticated", "auth_user_id", "auth_user_name"]:
		st.session_state.pop(key, None)


# Placeholder for Google OAuth - provide a button and docs hook

def google_login_button() -> None:
	st.info("Google login not configured. Click to simulate login for demo.")
	if st.button("Continue with Google (Demo)"):
		# Demo user
		email = "demo@dataviz.app"
		user = db.get_user_by_email(email)
		if not user:
			db.create_user(email=email, name="Demo User", password_hash=hash_password("demo"))
			user = db.get_user_by_email(email)
		st.session_state["auth_user_id"] = user["id"]
		st.session_state["auth_user_name"] = user["name"]
		st.session_state["authenticated"] = True
		st.success("Logged in as Demo User")
