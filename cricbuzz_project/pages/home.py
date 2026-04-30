import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Cricbuzz Dashboard",
    page_icon="🏏",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
    color: white;
}
h1, h2, h3 {
    color: #00ffcc;
}
.feature-box {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 12px;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("🏏 Cricbuzz Analytics Dashboard")

st.markdown("""
### 📊 Real-Time Cricket Insights Platform  
Analyze live cricket data, player stats, and match analytics using SQL + Streamlit.
""")

st.divider()

# ---------------- FEATURES SECTION ----------------
st.subheader("🚀 Key Features")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="feature-box">
    ⚡ <b>Live Match Tracking</b><br>
    View real-time cricket matches with live status updates.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-box">
    🧮 <b>SQL Analytics</b><br>
    Perform advanced queries and analyze match data.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
    📊 <b>Interactive Dashboard</b><br>
    Visualize insights using charts and KPIs.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-box">
    🔄 <b>CRUD Operations</b><br>
    Add, update, and manage match data.
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------------- PROJECT OVERVIEW ----------------
st.subheader("📌 Project Overview")

st.markdown("""
This project is built using:

- 🐍 **Python**
- 🗄️ **MySQL Database**
- 🌐 **Cricbuzz API**
- 📊 **Streamlit Dashboard**

### 🎯 Objectives:
- Collect live cricket data  
- Store structured data in database  
- Perform SQL-based analytics  
- Visualize insights in interactive UI  
""")

st.divider()

# ---------------- NAVIGATION GUIDE ----------------
st.subheader("🧭 How to Use")

st.markdown("""
👉 Use the **sidebar** to navigate:

- ⚡ **Live Matches** → View live cricket matches  
- 🧮 **SQL Analytics** → Run queries & view insights  
- 🔄 **CRUD Page** → Add/manage match data  

""")

st.divider()

# ---------------- KPI / HIGHLIGHT ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("⚡ Live Data", "Real-Time")

with col2:
    st.metric("🧠 Analytics", "SQL Powered")

with col3:
    st.metric("📊 Dashboard", "Interactive")

# ---------------- FOOTER ----------------
st.divider()
st.markdown("""
<center>
Developed by <b>Atharva Bhute</b> 🚀  
MCA Project | Data Analytics | Streamlit App
</center>
""", unsafe_allow_html=True)