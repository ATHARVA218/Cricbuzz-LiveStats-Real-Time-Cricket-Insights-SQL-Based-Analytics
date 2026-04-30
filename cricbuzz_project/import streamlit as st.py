import streamlit as st
from utils.db_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

query_map = {
    "All Matches": "SELECT * FROM matches ORDER BY match_date DESC",
    "Total Matches": "SELECT COUNT(*) FROM matches",
    "Matches by Status": "SELECT status, COUNT(*) FROM matches GROUP BY status",
    "Top Teams (Appearances)": """
        SELECT team, COUNT(*) AS appearances
        FROM (
            SELECT team1 AS team FROM matches
            UNION ALL
            SELECT team2 AS team FROM matches
        ) t
        GROUP BY team
        ORDER BY appearances DESC
    """
}

choice = st.selectbox("Choose Query", list(query_map.keys()))
cursor.execute(query_map[choice])
st.write(cursor.fetchall())