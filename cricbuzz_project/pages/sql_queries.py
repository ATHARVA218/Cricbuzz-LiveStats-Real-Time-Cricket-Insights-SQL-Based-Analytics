import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

st.title("🧮 SQL Analytics")

conn = get_connection()
cursor = conn.cursor()

# ---------------- KPI ----------------
cursor.execute("SELECT COUNT(*) FROM matches")
total_matches = cursor.fetchone()[0]
st.metric("🏏 Total Matches", total_matches)

# ---------------- QUERY MAP ----------------
query_map = {

    "All Matches": "SELECT * FROM matches ORDER BY match_date DESC",

    "Total Matches": "SELECT COUNT(*) AS total FROM matches",

    "Matches by Status": "SELECT status, COUNT(*) AS count FROM matches GROUP BY status",

    "Matches by Team (India)": """
        SELECT * FROM matches 
        WHERE team1 = 'India' OR team2 = 'India'
    """,

    "Top Match Descriptions": """
        SELECT match_desc, COUNT(*) AS total
        FROM matches 
        GROUP BY match_desc
        ORDER BY total DESC
    """,

    "Unique Teams": """
        SELECT DISTINCT team1 AS team FROM matches
        UNION
        SELECT DISTINCT team2 FROM matches
    """,

    "Matches with NULL Dates": """
        SELECT * FROM matches WHERE match_date IS NULL
    """,

    "Matches Count Per Day": """
        SELECT match_date, COUNT(*) AS total
        FROM matches 
        GROUP BY match_date
    """,

    "Matches Last 30 Days": """
        SELECT * FROM matches 
        WHERE match_date >= CURDATE() - INTERVAL 30 DAY
    """,

    "Top Teams (Appearances)": """
        SELECT team, COUNT(*) AS appearances
        FROM (
            SELECT team1 AS team FROM matches
            UNION ALL
            SELECT team2 FROM matches
        ) t
        GROUP BY team
        ORDER BY appearances DESC
    """,

    "Match Count by Day": """
        SELECT match_date, COUNT(*) AS total
        FROM matches
        GROUP BY match_date
        ORDER BY match_date DESC
    """
}

# ---------------- DROPDOWN ----------------
choice = st.selectbox("Choose Query", list(query_map.keys()))

try:
    cursor.execute(query_map[choice])
    data = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    df = pd.DataFrame(data, columns=columns)
    st.dataframe(df)

except Exception as e:
    st.error(f"Error: {e}")

# ---------------- CHART 1 ----------------
st.subheader("📊 Top Teams")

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
st.bar_chart(df_chart1.set_index("Team"))

# ---------------- CHART 2 ----------------
st.subheader("📊 Matches by Status")

cursor.execute("SELECT status, COUNT(*) FROM matches GROUP BY status")
data = cursor.fetchall()

df_chart2 = pd.DataFrame(data, columns=["Status", "Count"])
st.bar_chart(df_chart2.set_index("Status"))