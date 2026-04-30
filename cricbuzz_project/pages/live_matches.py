import streamlit as st
from utils.api import get_live_matches
from utils.db_connection import get_connection

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Live Matches",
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
.match-card {
    background-color: #1c1f26;
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("⚡ Live Cricket Matches")

# ---------------- DB CONNECTION ----------------
conn = get_connection()
cursor = conn.cursor()

# ---------------- FETCH API DATA ----------------
data = get_live_matches()

# ---------------- FILTER ----------------
st.sidebar.header("🔍 Filters")
search_team = st.sidebar.text_input("Search Team")

# ---------------- LIVE MATCHES DISPLAY ----------------
match_count = 0

for type_match in data.get("typeMatches", []):
    for series in type_match.get("seriesMatches", []):
        series_data = series.get("seriesAdWrapper")
        if not series_data:
            continue

        for match in series_data.get("matches", []):
            info = match.get("matchInfo", {})

            team1 = info.get("team1", {}).get("teamName", "N/A")
            team2 = info.get("team2", {}).get("teamName", "N/A")
            status = info.get("status", "N/A")

            # ---------------- FILTER LOGIC ----------------
            if search_team:
                if search_team.lower() not in team1.lower() and search_team.lower() not in team2.lower():
                    continue

            match_count += 1

            with st.container():
                st.markdown(f"""
                <div class="match-card">
                    <h3>🏏 {team1} vs {team2}</h3>
                    <p><b>Status:</b> {status}</p>
                </div>
                """, unsafe_allow_html=True)

# ---------------- KPI ----------------
st.metric("📊 Live Matches", match_count)

# ---------------- INSERT SECTION ----------------
st.divider()
st.subheader("➕ Add Match to Database")

col1, col2, col3 = st.columns(3)

with col1:
    team1_input = st.text_input("Team 1")

with col2:
    team2_input = st.text_input("Team 2")

with col3:
    status_input = st.text_input("Status")

if st.button("Insert Match"):
    if team1_input and team2_input:
        try:
            cursor.execute(
                "INSERT INTO matches (team1, team2, status) VALUES (%s, %s, %s)",
                (team1_input, team2_input, status_input if status_input else "N/A")
            )
            conn.commit()
            st.success("✅ Match Added Successfully!")
        except Exception as e:
            st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠️ Please fill all fields")

# ---------------- QUICK STATS ----------------
st.divider()
st.subheader("📊 Quick Stats")

col1, col2 = st.columns(2)

# -------- Top Teams --------
cursor.execute("""
SELECT team, COUNT(*) AS appearances
FROM (
    SELECT team1 AS team FROM matches
    UNION ALL
    SELECT team2 FROM matches
) t
GROUP BY team
ORDER BY appearances DESC
LIMIT 5
""")

top_teams = cursor.fetchall()

with col1:
    st.write("🏆 Top Teams")
    for team in top_teams:
        st.write(f"{team[0]} — {team[1]} matches")

# -------- Matches by Status --------
cursor.execute("SELECT status, COUNT(*) FROM matches GROUP BY status")
status_data = cursor.fetchall()

with col2:
    st.write("📌 Status Distribution")
    for s in status_data:
        st.write(f"{s[0]} — {s[1]}")