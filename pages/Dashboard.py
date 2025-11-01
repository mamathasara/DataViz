import streamlit as st
import pandas as pd
import numpy as np

# ------------------------------
# Page Config (hide sidebar only here)
# ------------------------------
st.set_page_config(
    page_title="Reference Dashboard",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------------------------
# Custom Black & Gold Theme
# ------------------------------
st.markdown(
    """
    <style>
    body, html, .main, .block-container, [data-testid="stAppViewContainer"] {
        background: #000 !important;
        color: white !important;
    }
    .main .block-container {
        padding:20px !important;
		padding-top:40px !important  ;
        max-width: 100% !important;
    }
    h1, h2, h3, h4, h5 {
        color: #FFD700 !important;
        text-shadow: 0 0 8px #FFD700;
    }
    /* 🔹 Metric cards */
    .stMetric {
        background: linear-gradient(135deg, #111 0%, #222 100%);
        padding: 15px;
        border-radius: 12px;
        border: 2px solid #FFD700;
        box-shadow: 0 4px 12px rgba(255,215,0,0.2);
        color: white !important;
    }
    .stMetric label, .stMetric span, .stMetric div {
        color: white !important;
    }
    /* 🔹 Buttons (normal + download buttons) */
    .stButton>button, .stDownloadButton>button {
        background: linear-gradient(135deg, #FFD700, #FFA500) !important;
        color: black !important; /* black text */
        border-radius: 8px !important;
        font-weight: bold !important;
        padding: 10px 20px !important;
        margin-top: 5px !important;
    }
    /* 🔹 DataFrame */
    .stDataFrame {
        border: 2px solid #FFD700;
        border-radius: 12px;
        color: white !important;
    }
    .stDataFrame table, .stDataFrame div {
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------------------
# 🎯 Dashboard Title
# ------------------------------
st.markdown("## 🎯 Reference Dashboard")

# ------------------------------
# Load Dataset
# ------------------------------
try:
    income_data = pd.read_csv("./data/income_dataset.csv")
    st.success("✅ Loaded Income Dataset successfully!")
except Exception as e:
    st.error(f"⚠️ Error loading income dataset: {e}")
    # Fallback sample dataset
    income_data = pd.DataFrame({
        'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        'Sales': [120, 150, 180, 200, 220, 250],
        'Marketing_Spend': [50, 60, 70, 80, 90, 100],
        'Customers': [100, 120, 140, 160, 180, 200],
        'Region': ['North', 'South', 'North', 'South', 'North', 'South']
    })

# ------------------------------
# 📊 Power BI Embed
# ------------------------------
st.markdown("### 📊 Power BI Dashboard")
st.markdown(
    """
    <div style="background: #111; border-radius: 12px; padding: 20px; margin: 20px 0;
                border: 2px solid #FFD700; box-shadow: 0 4px 15px rgba(255,215,0,0.3);">
        <h4 style="color: #FFD700; margin-bottom: 15px;">📈 Income Analysis Dashboard</h4>
        <p style="color: #ccc; margin-bottom: 20px;">
            Interactive Power BI dashboard showing comprehensive income analysis and trends.
        </p>
        <div style="text-align: center;">
            <iframe 
                title="Income Analysis Dashboard" 
                width="100%" 
                height="600" 
                src="https://app.powerbi.com/view?r=eyJrIjoiZmQxMGE0ODktODhkOS00OTQ2LTlkMzMtNmNkYzIxYjk0NDA0IiwidCI6IjUxN2ZlNmQ4LWU5YTAtNDI4ZS05Y2M4LWE3MzJiZTcwZTUwNiJ9" 
                frameborder="0" 
                allowFullScreen="true">
            </iframe>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ------------------------------
# 📊 Key Metrics
# ------------------------------
st.markdown("### 📊 Key Metrics")

numeric_cols = income_data.select_dtypes(include=[np.number]).columns.tolist()
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Records", len(income_data))

with col2:
    st.metric("Columns", len(income_data.columns))

with col3:
    quality = (
        (income_data.shape[0] * income_data.shape[1] - income_data.isnull().sum().sum()) 
        / (income_data.shape[0] * income_data.shape[1]) * 100
    )
    st.metric("Data Quality", f"{quality:.1f}%")

with col4:
    if numeric_cols:
        total_value = income_data[numeric_cols[0]].sum()
        st.metric("Total Value", f"${total_value:,.2f}")
    else:
        st.metric("Categorical Data", "Yes")

# ------------------------------
# 📋 Dataset Preview
# ------------------------------
st.markdown("### 📋 Dataset Preview")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Rows", income_data.shape[0])
with col2:
    st.metric("Columns", income_data.shape[1])
with col3:
    st.metric("Null Values", income_data.isnull().sum().sum())

st.dataframe(income_data.head(10), use_container_width=True)

# ------------------------------
# 💡 Insights
# ------------------------------
st.markdown("### 💡 Key Insights")

categorical_cols = income_data.select_dtypes(include=['object']).columns.tolist()

insights = f"""
**Income Dataset Analysis:**
- Dataset contains {income_data.shape[0]} records with {income_data.shape[1]} columns
- Numeric columns: {', '.join(numeric_cols) if numeric_cols else 'None'}
- Categorical columns: {', '.join(categorical_cols) if categorical_cols else 'None'}
- Data quality: {quality:.1f}% complete

**Power BI Dashboard Features:**
- Interactive visualizations with drill-down capabilities 
- Real-time data filtering and slicing 
- Comprehensive income analysis and trends 
- Professional dashboard design with consistent theming 
- Mobile-responsive layout for accessibility

 **Dashboard Design Methodology:** 
 - Used Power BI for advanced analytics and visualization 
 - Implemented interactive filters and slicers 
 - Created multiple chart types for comprehensive analysis 
 - Applied consistent color scheme and branding 
 - Optimized for both desktop and mobile viewing
"""

st.markdown(insights)

# ------------------------------
# 📥 Downloads
# ------------------------------
st.markdown("### 📥 Downloads")

col1, col2 = st.columns(2)
with col1:
    csv = income_data.to_csv(index=False)
    st.download_button(
        label="📥 Download Income Dataset",
        data=csv,
        file_name="income_dataset.csv",
        mime="text/csv"
    )
with col2:
    st.download_button(
        label="📄 Download Insights",
        data=insights,
        file_name="income_dashboard_insights.txt",
        mime="text/plain"
    )
