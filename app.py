import os
import streamlit as st
import time

from db import init_db
from auth import signup, login, google_login_button, logout

# Initialize DB once
if "_db_init" not in st.session_state:
	init_db()
	st.session_state["_db_init"] = True

st.set_page_config(page_title="DataViz", layout="wide", initial_sidebar_state="collapsed")

# Landing page (pre-login) uses the provided full-screen hero
if not st.session_state.get("authenticated"):
	st.markdown(
		"""
		<style>
		/* Cache bust - updated styles */
		html, body {height: 100%; width: 100%; margin: 0 !important; padding: 0 !important; background: #000; overflow-x: hidden;}
		[data-testid="stSidebar"], [data-testid="stSidebarNav"] {display: none !important;}
		.header-row {width: 100vw; display: flex; flex-direction: row; align-items: center; justify-content: space-between; background: #000; margin: 0; padding: 40px 40px 0 40px; box-sizing: border-box;}
		.brand-title {font-size: 3.5em; color: #FFD700;text-align:center;left:30px; font-weight: 900; text-shadow: 0 0 5px #FFD700, 0 0 5px #FFD700;}
		.hero-sub {font-size: 1.2em; color: #FFD700; text-align: center; margin: 6px 0 0 0; font-weight: 500; letter-spacing: 1px; font-style: italic;}
		.fullpage-iframe {position: fixed; left:0; top:0; width:100vw; height:100vh; border:none;}
		.overlay-title {position: fixed; width:100%; top:64px; text-align:center;left:30px; z-index:2}
		.login-overlay {position: fixed; top: 20px; right: 20px; z-index: 1000; background: rgba(0,0,0,0.8); padding: 8px 16px; border-radius: 8px; border: 1px solid #FFD700;}
		.login-btn-fixed {
			position: fixed !important;
			top: 5px !important;
			right: 5px !important;
			z-index: 9999 !important;
			background: linear-gradient(90deg, #FFD700 0%, #87CEEB 100%) !important;
			color: #000 !important;
			border: none !important;
			border-radius: 8px !important;
			padding: 10px 20px !important;
			font-weight: 600 !important;
			font-size: 14px !important;
			cursor: pointer !important;
			box-shadow: 0 4px 15px rgba(255,215,0,0.3) !important;
			transition: all 0.2s ease !important;
			margin-top: 0px !important;
		}
		.login-btn-fixed:hover {
			transform: translateY(-2px) !important;
			box-shadow: 0 6px 20px rgba(255,215,0,0.4) !important;
			color: #000 !important;
		}
		</style>
		<div class="overlay-title"> 
			<div class="brand-title">Welcome to DataViz📊</div>
			<div class="hero-sub">play with data and enjoy its visuals</div>
		</div>
		<iframe class="fullpage-iframe" src="https://my.spline.design/aidatamodelinteraction-HucbPaQIFixvVcnZdw1LdCTA/" allowfullscreen></iframe>
		""",
		unsafe_allow_html=True,
	)
	
	# Fixed login button at top right
	st.markdown('<button class="login-btn-fixed" onclick="window.parent.postMessage({type:\'navigate_login\'},\'*\')">Login</button>', unsafe_allow_html=True)
	
	# Also add a Streamlit button as backup
	st.markdown(
    """
    <style>
    div.stButton > button:first-child {
        position:absolute;
		top:20px;
		left:20px;
        background: linear-gradient(90deg, #FFD700, #FFA500, #FFFF00);
        color: black;
        font-weight: 700;
        border: 2px solid #FFD700;
        border-radius: 10px;
        padding:0px;
		margin:0;
        box-shadow: 0 0 10px #FFD700, 0 0 20px #FFA500;
        transition: all 0.3s ease;
    }
    div.stButton > button:hover {
        box-shadow: 0 0 20px #FFD700, 0 0 30px #FFA500;
        transform: scale(1.05);
    }
    </style>
    """,
    unsafe_allow_html=True
    )
	col1, col2, col3 = st.columns([8, 1, 1])
	with col3:
		if st.button("Login", key="login_btn", use_container_width=True):
			st.switch_page("pages/Login.py")
	
	st.stop()

# Custom layout for authenticated users
st.markdown(
	"""
	<style>
	/* Hide default Streamlit sidebar completely */
	[data-testid="stSidebar"] {display: none !important;}
	[data-testid="stSidebarNav"] {display: none !important;}
	[data-testid="stSidebarContent"] {display: none !important;}
	[data-testid="stSidebarUserContent"] {display: none !important;}
	
	/* Hide sidebar toggle button */
	[data-testid="stSidebarToggle"] {display: none !important;}
	
	/* Ensure main content takes full width */
	.main .block-container {
		max-width: 100% !important;
		padding-left: 0 !important;
		padding-right: 0 !important;
	}
	
	/* Custom top navigation bar */
	.custom-topbar {
		position: fixed;
		top: 0;
		left: 0;
		right: 0;
		height: 60px;
		background: linear-gradient(90deg, #000 0%, #111 100%);
		border-bottom: 2px solid #FFD700;
		display: flex;
		align-items: center;
		justify-content: space-between;
		padding: 0 20px;
		z-index: 1000;
		box-shadow: 0 2px 10px rgba(0,0,0,0.5);
	}
	
	/* Make entire page black background */
	body, html, .main, .block-container, [data-testid="stAppViewContainer"] {
		background: #000 !important;
	}
	
	/* Remove all padding and margins */
	.main .block-container {
		padding: 0 !important;
		margin: 0 !important;
		max-width: 100% !important;
	}
	
	/* Remove all gaps and padding */
	.main .block-container {
		padding: 0 !important;
		margin: 0 !important;
		max-width: 100% !important;
	}
	
	/* Ensure content starts right below topbar */
	.main-content {
		margin-top: 60px !important;
		background: #000 !important;
		min-height: calc(100vh - 60px) !important;
		padding: 0 !important;
	}
	
	/* Remove any top spacing */
	.stApp > div {
		padding-top: 0 !important;
		margin-top: 0 !important;
	}
	
	/* Fix welcome box positioning */
	.welcome-section {
		margin-top: 0 !important;
		padding-top: 10px !important;
	}
	
	/* DataViz branding in top-left */
	.dataviz-brand {
		font-size: 1.8rem;
		font-weight: 800;
		color: #FFD700;
		text-shadow: 0 0 10px #FFD700;
		margin: 0;
	}
	
	/* Top navigation button styling */
	.stButton > button {
		background: #222 !important;
		color: #fff !important;
		border: 1px solid #333 !important;
		padding: 8px 12px !important;
		border-radius: 6px !important;
		font-size: 14px !important;
		transition: all 0.2s ease !important;
		height: auto !important;
	}
	
	.stButton > button:hover {
		background: #FFD700 !important;
		color: #000 !important;
		transform: translateY(-1px) !important;
	}
	
	/* Top right navigation */
	.top-nav {
		display: flex;
		align-items: center;
		gap: 15px;
	}
	
	.nav-icon {
		background: #222;
		color: #fff;
		border: 1px solid #333;
		padding: 8px 12px;
		border-radius: 6px;
		cursor: pointer;
		transition: all 0.2s ease;
		font-size: 14px;
	}
	
	.nav-icon:hover {
		background: #FFD700;
		color: #000;
		transform: translateY(-1px);
	}
	
	/* Custom left sidebar */
	.custom-sidebar {
		position: fixed;
		left: 0;
		top: 60px;
		width: 250px;
		height: calc(100vh - 60px);
		background: linear-gradient(180deg, #111 0%, #000 100%);
		border-right: 2px solid #FFD700;
		padding: 20px 0;
		z-index: 999;
		overflow-y: auto;
	}
	
	.sidebar-item {
		display: block;
		width: 100%;
		padding: 15px 25px;
		color: #fff;
		text-decoration: none;
		border: none;
		background: transparent;
		cursor: pointer;
		transition: all 0.2s ease;
		font-size: 16px;
		font-weight: 500;
		text-align: left;
	}
	
	.sidebar-item:hover {
		background: #FFD700;
		color: #000;
		transform: translateX(5px);
	}
	
	.sidebar-item.active {
		background: #FFD700;
		color: #000;
		border-right: 4px solid #000;
	}
	
	/* Main content area */
	.main-content {
		margin-left: 250px;
		margin-top: 60px;
		padding: 20px;
		min-height: calc(100vh - 100px);
		background: #000;
	}
	
	/* Welcome message */
	.welcome-msg {
		color: #FFD700;
		font-size: 1.2rem;
		margin-bottom: 20px;
		padding: 15px;
		background: linear-gradient(90deg, #111 0%, #222 100%);
		border-radius: 8px;
		border-left: 4px solid #FFD700;
	}
	</style>
	""",
	unsafe_allow_html=True
)

# Top navigation bar with profile dropdown
st.markdown(
    """
    <div style="position: fixed; top: 0; left: 0; right: 0; height: 60px; background: linear-gradient(90deg, #000 0%, #111 100%); border-bottom: 2px solid #FFD700; display: flex; align-items: center; justify-content: space-between; padding: 0 20px; z-index: 1000; box-shadow: 0 2px 10px rgba(0,0,0,0.5);">
        <div style="font-size: 1.8rem; font-weight: 800; color: #FFD700; text-shadow: 0 0 10px #FFD700;">DataViz📊</div>
        <div style="display: flex; align-items: center; gap: 15px;">
            <button onclick="alert('Notifications')" style="background: #222; color: #fff; border: 1px solid #333; padding: 8px 12px; border-radius: 6px; cursor: pointer; transition: all 0.2s ease; font-size: 14px;" onmouseover="this.style.background='#FFD700'; this.style.color='#000'; this.style.transform='translateY(-1px)'" onmouseout="this.style.background='#222'; this.style.color='#fff'; this.style.transform='translateY(0)'">🔔</button>
            <div style="position: relative; display: inline-block;">
                <button onclick="toggleProfileDropdown()" style="background: #222; color: #fff; border: 1px solid #333; padding: 8px 12px; border-radius: 6px; cursor: pointer; transition: all 0.2s ease; font-size: 14px;" onmouseover="this.style.background='#FFD700'; this.style.color='#000'; this.style.transform='translateY(-1px)'" onmouseout="this.style.background='#222'; this.style.color='#fff'; this.style.transform='translateY(0)'">👤 """ + st.session_state.get('auth_user_name', 'User') + """ ▼</button>
                <div id="profileDropdown" style="display: none; position: absolute; top: 100%; right: 0; background: #222; border: 1px solid #333; border-radius: 6px; box-shadow: 0 4px 15px rgba(0,0,0,0.3); z-index: 1001; min-width: 150px;">
                    <button onclick="window.location.href='?page=profile'" style="display: block; width: 100%; padding: 10px 15px; background: transparent; color: #fff; border: none; text-align: left; cursor: pointer; transition: all 0.2s ease;" onmouseover="this.style.background='#FFD700'; this.style.color='#000'" onmouseout="this.style.background='transparent'; this.style.color='#fff'">👤 Profile</button>
                    <button onclick="window.location.reload()" style="display: block; width: 100%; padding: 10px 15px; background: transparent; color: #fff; border: none; text-align: left; cursor: pointer; transition: all 0.2s ease;" onmouseover="this.style.background='#FFD700'; this.style.color='#000'" onmouseout="this.style.background='transparent'; this.style.color='#fff'">🚪 Logout</button>
                </div>
            </div>
        </div>
    </div>
    
    <script>
    function toggleProfileDropdown() {
        var dropdown = document.getElementById('profileDropdown');
        dropdown.style.display = dropdown.style.display === 'none' ? 'block' : 'none';
    }
    
    // Close dropdown when clicking outside
    document.addEventListener('click', function(event) {
        var dropdown = document.getElementById('profileDropdown');
        var button = event.target.closest('button');
        if (!button || !button.onclick || button.onclick.toString().indexOf('toggleProfileDropdown') === -1) {
            dropdown.style.display = 'none';
        }
    });
    </script>
    """,
    unsafe_allow_html=True
)

# Custom sidebar
st.markdown(
	"""
	<div class="custom-sidebar">
		<button class="sidebar-item active" onclick="window.location.href='?page=home'">🏠 Home</button>
		<button class="sidebar-item" onclick="window.location.href='?page=dashboard'">📊 Dashboard</button>
		<button class="sidebar-item" onclick="window.location.href='?page=datalens'">🔍 DataLens</button>
		<button class="sidebar-item" onclick="window.location.href='?page=media'">📱 Media</button>
		<button class="sidebar-item" onclick="window.location.href='?page=feedback'">💬 Feedback</button>
	</div>
	""",
	unsafe_allow_html=True
)

# Main content area
st.markdown('<div class="main-content">', unsafe_allow_html=True)

# Get current page from URL parameters
page = st.query_params.get("page", "home")

# Route to appropriate page
if page == "dashboard":
	st.switch_page("pages/Dashboard.py")
elif page == "datalens":
	st.switch_page("pages/DataLens.py")
elif page == "media":
	st.switch_page("pages/Media.py")
elif page == "feedback":
	st.switch_page("pages/Feedback.py")
elif page == "profile":
	st.switch_page("pages/Profile.py")
elif page == "ai_chatbot":
	st.switch_page("pages/AI_Chatbot.py")
else:
	# Default to Home page
	st.switch_page("pages/Home.py")

st.markdown('</div>', unsafe_allow_html=True)
