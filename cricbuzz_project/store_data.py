from utils.api import get_live_matches
from utils.db_connection import get_connection

data = get_live_matches()

conn = get_connection()
cursor = conn.cursor()

for type_match in data.get("typeMatches", []):
    for series in type_match.get("seriesMatches", []):

        series_data = series.get("seriesAdWrapper")
        if not series_data:
            continue

        for match in series_data.get("matches", []):

            match_info = match.get("matchInfo", {})

            match_id = match_info.get("matchId", 0)
            team1 = match_info.get("team1", {}).get("teamName", "Unknown")
            team2 = match_info.get("team2", {}).get("teamName", "Unknown")
            status = match_info.get("status", "N/A")
            match_desc = match_info.get("matchDesc", "N/A")

            try:
                cursor.execute(
                    """
                    INSERT INTO matches (match_id, team1, team2, status, match_desc)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (match_id, team1, team2, status, match_desc)
                )
            except:
                pass  # ignore duplicates

conn.commit()
print("✅ Data inserted successfully")

s