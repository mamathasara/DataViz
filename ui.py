import streamlit as st


def set_base_page_config() -> None:
	st.set_page_config(page_title="DataViz", layout="wide")


def inject_theme_css() -> None:
	st.markdown(
		"""
		<style>
		:root { --gold:#FFD700; --bg:#000; --panel:#0a0a0a; --text:#eaeaea; }
		body { background: var(--bg); }
		.dataviz-topbar { display:flex; justify-content:space-between; align-items:center; padding:12px 16px; position:sticky; top:0; z-index:100; background:linear-gradient(180deg,#000 0%,#000c 100%); border-bottom:1px solid #111; }
		.dataviz-brand { font-weight:800; color:var(--gold); text-shadow:0 0 10px var(--gold); }
		.top-icons { display:flex; gap:12px; align-items:center; }
		.icon-btn { background:#222; color:#fff; border:1px solid #333; padding:6px 10px; border-radius:8px; cursor:pointer; }
		.floating-ai { position:fixed; right:22px; bottom:22px; z-index:999; }
		.floating-ai button { background:var(--gold); color:#000; font-weight:800; padding:12px 16px; border:none; border-radius:24px; box-shadow:0 6px 20px #0008; cursor:pointer; }
		/* Collapsible Sidebar */
		.css-1d391kg, .css-1l02zno { background:#050505 !important; }
		</style>
		""",
		unsafe_allow_html=True,
	)


def require_login_guard() -> bool:
	if not st.session_state.get("authenticated"):
		st.warning("Please login from the main app to access this page.")
		st.stop()
		return False
	return True


def render_top_bar(user_name: str) -> None:
	inject_theme_css()
	st.markdown(
		"""
		<div class="dataviz-topbar">
			<div class="dataviz-brand">DataViz</div>
			<div class="top-icons">
				<span>🔔</span>
				<span>👤</span>
			</div>
		</div>
		""",
		unsafe_allow_html=True,
	)


def floating_ai_button() -> None:
	with st.container():
		st.markdown(
			"""
			<div class="floating-ai">
				<button onclick="window.parent.postMessage({type:'toggle_ai'}, '*')">AI Assistant</button>
			</div>
			""",
			unsafe_allow_html=True,
		)



