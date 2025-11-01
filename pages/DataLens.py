import os
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import requests
from ui import require_login_guard
from db import save_dataset

# ------------------------------
# Page Config
# ------------------------------
st.set_page_config(
    page_title="DataLens - Smart Dataset Insights",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------------------------
# Remove Streamlit Default UI
# ------------------------------
hide_streamlit_style = """
    <style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)
# ------------------------------
# Remove Streamlit Sidebar
# ------------------------------
hide_sidebar = """
    <style>
    [data-testid="stSidebar"] {display: none;}
    </style>
"""
st.markdown(hide_sidebar, unsafe_allow_html=True)

# ------------------------------
# Custom Theme (Black + Gold)
# ------------------------------
st.markdown(
    """
    <style>
    body, html, .main, .block-container, [data-testid="stAppViewContainer"] {
        background: #000 !important;
        color: white !important;
    }
    h1, h2, h3, h4, h5 {
        color: #FFD700 !important;
        text-shadow: 0 0 6px #FFD700;
    }
    .stDataFrame, .stMetric {
        border: 2px solid #FFD700 !important;
        border-radius: 10px !important;
        color: white !important;
    }
    .stButton>button, .stDownloadButton>button {
        background: linear-gradient(135deg, #FFD700, #FFA500) !important;
        color: black !important;
        border-radius: 8px !important;
        font-weight: bold !important;
        padding: 8px 18px !important;
        margin: 6px 4px;
    }
    /* Force all matplotlib/pyplot charts same height */
    div[data-testid="stPlotlyChart"] > div, 
    div[data-testid="stVegaLiteChart"], 
    div[data-testid="stPyplotChart"] {
        height: 350px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------------------
# Auth & Top Bar (icons only, no text)
# ------------------------------
require_login_guard()


# ------------------------------
# Main Header
# ------------------------------
st.markdown("## 📂 DataLens – Upload Dataset & Get Insights")

# ------------------------------
# File Upload
# ------------------------------
uploaded = st.file_uploader("📤 Upload a CSV or Excel file", type=["csv", "xlsx", "xls"])

def _load_df(file) -> pd.DataFrame:
    name = file.name.lower()
    if name.endswith(".csv"):
        return pd.read_csv(file)
    return pd.read_excel(file)

if uploaded:
    df = _load_df(uploaded)
    st.success(f"✅ Loaded dataset with {df.shape[0]} rows × {df.shape[1]} columns")

    # --------------------------
    # Preview & Summary (side by side, same width)
    # --------------------------
    st.markdown("### 📋 Dataset Preview & Quick Summary")
    left, right = st.columns(2)

    with left:
        st.subheader("Data Preview")
        st.dataframe(df.head(20), use_container_width=True)

    with right:
        st.subheader("Quick Summary")
        st.dataframe(df.describe(include="all").transpose(), use_container_width=True)

    # --------------------------
    # Sample Visualizations (aligned same row, same height)
    # --------------------------
    st.markdown("### 📈 Sample Visualizations")

    num_cols = df.select_dtypes(include=["number"]).columns.tolist()

    if len(num_cols) >= 2:
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"**📊 Distribution of {num_cols[0]}**")
            fig, ax = plt.subplots(figsize=(4, 3))
            sns.histplot(df[num_cols[0]], kde=True, ax=ax, color="gold")
            ax.set_facecolor("black")
            ax.set_title(f"Distribution of {num_cols[0]}", color="white")
            st.pyplot(fig, use_container_width=True)

        with col2:
            st.markdown("**🔥 Correlation Heatmap**")
            fig, ax = plt.subplots(figsize=(4, 3))
            sns.heatmap(df[num_cols].corr(), annot=True, cmap="inferno", ax=ax)
            ax.set_title("Correlation", color="white")
            st.pyplot(fig, use_container_width=True)

        with col3:
            st.markdown(f"**🟠 Scatter: {num_cols[0]} vs {num_cols[1]}**")
            fig, ax = plt.subplots(figsize=(4, 3))
            sns.scatterplot(x=df[num_cols[0]], y=df[num_cols[1]], ax=ax, color="orange")
            ax.set_facecolor("black")
            ax.set_title("Scatter Plot", color="white")
            st.pyplot(fig, use_container_width=True)

    elif len(num_cols) == 1:
        st.markdown(f"**📊 Distribution of {num_cols[0]}**")
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.histplot(df[num_cols[0]], kde=True, ax=ax, color="gold")
        ax.set_facecolor("black")
        ax.set_title(f"Distribution of {num_cols[0]}", color="white")
        st.pyplot(fig, use_container_width=True)
    else:
        st.info("ℹ️ No numeric columns found for quick visualization.")

    # --------------------------
    # AI Suggestions
    # --------------------------
    st.markdown("### 🤖 AI-Powered Insights")

    api_key = "Your-OpenAI-API-Key-Here"

    prompt = f"""
    You are a professional data visualization assistant. Given the dataframe columns and dtypes below, provide:
    - Recommended columns for bar chart, pie chart, scatter plot
    - 4–6 bullet points on how to design a dashboard for this dataset
    Columns: {list(df.columns)}
    dtypes: {df.dtypes.astype(str).to_dict()}
    """

    try:
        resp = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": "gpt-4o-mini",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3,
            },
            timeout=60,
        )
        resp.raise_for_status()
        ai_text = resp.json()["choices"][0]["message"]["content"]

        st.markdown(
            f"""
            <div style="background:#111; border:2px solid #FFD700; border-radius:12px; padding:15px; 
                        box-shadow:0 4px 12px rgba(255,215,0,0.3); color:white;">
                {ai_text}
            </div>
            """,
            unsafe_allow_html=True,
        )
    except Exception as e:
        st.error(f"⚠️ AI suggestion failed: {e}")

    # --------------------------
    # Save Dataset Button (bottom)
    # --------------------------
    st.divider()
    if st.button("💾 Save to My Datasets"):
        path = save_dataset(
            int(st.session_state.get("auth_user_id")),
            uploaded.name,
            uploaded.getvalue()
        )
        st.success(f"✅ Saved to {path}")

else:
    st.info("📥 Upload a dataset to begin.")

