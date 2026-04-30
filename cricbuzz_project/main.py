import streamlit as st
import pandas as pd
import plotly.express as px
from utils.db_connection import get_connection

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
.stMetric {
    background-color: #1c1f26;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("🏏 Cricbuzz Analytics Dashboard")
st.markdown("### 📊 Real-time Cricket Data Analysis using SQL + Streamlit")

# ---------------- SIDEBAR ----------------
st.sidebar.header("🔍 Filters")
team_filter = st.sidebar.text_input("Search Team")

st.sidebar.success("✅ System Ready")
st.sidebar.write("Developed by Atharva")

# ---------------- DB CONNECTION ----------------
conn = get_connection()
cursor = conn.cursor()

# ---------------- KPI SECTION ----------------
col1, col2 = st.columns(2)

cursor.execute("SELECT COUNT(*) FROM matches")
total_matches = cursor.fetchone()[0]

with col1:
    st.metric("🏏 Total Matches", total_matches)

cursor.execute("SELECT COUNT(DISTINCT team1) FROM matches")
teams = cursor.fetchone()[0]

with col2:
    st.metric("👥 Unique Teams", teams)

# ---------------- QUERY MAP ----------------
query_map = {
    "All Matches": "SELECT * FROM matches ORDER BY match_date DESC",

    "Matches by Status": "SELECT status, COUNT(*) AS count FROM matches GROUP BY status",

    "Top Teams": """
        SELECT team, COUNT(*) AS appearances
        FROM (
            SELECT team1 AS team FROM matches
            UNION ALL
            SELECT team2 FROM matches
        ) t
        GROUP BY team
        ORDER BY appearances DESC
    """,

    "Matches Last 30 Days": """
        SELECT * FROM matches 
        WHERE match_date >= CURDATE() - INTERVAL 30 DAY
    """,

    "Match Count by Day": """
        SELECT match_date, COUNT(*) AS total
        FROM matches
        GROUP BY match_date
        ORDER BY match_date DESC
    """
}

# ---------------- QUERY SELECTION ----------------
choice = st.selectbox("📌 Select Query", list(query_map.keys()))

# ---------------- EXECUTE QUERY ----------------
try:
    with st.spinner("Loading data..."):
        cursor.execute(query_map[choice])
        data = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

        df = pd.DataFrame(data, columns=columns)

        # ---------------- FILTER ----------------
        if team_filter and "team1" in df.columns:
            df = df[
                df["team1"].str.contains(team_filter, case=False, na=False) |
                df["team2"].str.contains(team_filter, case=False, na=False)
            ]

        st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(f"❌ Error: {e}")

# ---------------- CHART SECTION ----------------
st.subheader("📊 Visual Insights")

col1, col2 = st.columns(2)

# -------- Top Teams Chart --------
cursor.execute("""
SELECT team, COUNT(*) AS appearances
FROM (
    SELECT team1 AS team FROM matches
    UNION ALL
    SELECT team2 FROM matches
) t
GROUP BY team
ORDER BY appearances DESC
LIMIT 10
""")

data = cursor.fetchall()
df_chart1 = pd.DataFrame(data, columns=["Team", "Matches"])

fig1 = px.bar(
    df_chart1,
    x="Team",
    y="Matches",
    title="🏆 Top Teams",
    color="Matches",
    color_continuous_scale="teal"
)

with col1:
    st.plotly_chart(fig1, use_container_width=True)

# -------- Match Status Chart --------
cursor.execute("SELECT status, COUNT(*) FROM matches GROUP BY status")
data = cursor.fetchall()

df_chart2 = pd.DataFrame(data, columns=["Status", "Count"])

fig2 = px.pie(
    df_chart2,
    names="Status",
    values="Count",
    title="📊 Match Status Distribution"
)

with col2:
    st.plotly_chart(fig2, use_container_width=True)