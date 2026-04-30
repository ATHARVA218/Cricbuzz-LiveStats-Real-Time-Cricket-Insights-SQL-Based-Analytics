import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

st.title("🔄 Add Match")

# -----------------------------
# DB CONNECTION
# -----------------------------
conn = get_connection()
cursor = conn.cursor()

# -----------------------------
# ➕ INSERT MATCH
# -----------------------------
team1 = st.text_input("Team 1")
team2 = st.text_input("Team 2")
status = st.text_input("Status")

if st.button("Add Match"):
    if team1 and team2:
        try:
            cursor.execute(
                "INSERT INTO matches (team1, team2, status) VALUES (%s, %s, %s)",
                (team1, team2, status if status else "N/A")
            )
            conn.commit()
            st.success("✅ Match Added Successfully!")

            # 🔥 Refresh page after insert
            st.rerun()

        except Exception as e:
            st.error(f"❌ Error inserting data: {e}")
    else:
        st.warning("⚠️ Please enter both team names")

# -----------------------------
# 📊 SHOW DATA
# -----------------------------
st.subheader("📋 All Matches")

try:
    cursor.execute("SELECT * FROM matches")
    data = cursor.fetchall()

    columns = [col[0] for col in cursor.description]
    df = pd.DataFrame(data, columns=columns)

    st.dataframe(df)

    # -----------------------------
    # 📈 KPI
    # -----------------------------
    st.metric("🏏 Total Matches", len(df))

    # -----------------------------
    # 📊 CHART: Matches by Status
    # -----------------------------
    if "status" in df.columns:
        status_df = df["status"].value_counts().reset_index()
        status_df.columns = ["Status", "Count"]

        st.subheader("📊 Matches by Status")
        st.bar_chart(status_df.set_index("Status"))

except Exception as e:
    st.error(f"❌ Error loading data: {e}")