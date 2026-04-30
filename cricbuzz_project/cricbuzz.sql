CREATE DATABASE cricbuzz_db;
USE cricbuzz_db;
CREATE TABLE players (
    player_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    country VARCHAR(50),
    role VARCHAR(50),
    batting_style VARCHAR(50),
    bowling_style VARCHAR(50)
);

CREATE TABLE teams (
    team_id INT PRIMARY KEY AUTO_INCREMENT,
    team_name VARCHAR(50),
    country VARCHAR(50)
);

CREATE TABLE matches (
    match_id INT PRIMARY KEY AUTO_INCREMENT,
    team1 VARCHAR(50),
    team2 VARCHAR(50),
    winner VARCHAR(50),
    venue VARCHAR(100),
    match_date DATE
);


DROP TABLE matches;

CREATE TABLE matches (
    match_id BIGINT PRIMARY KEY,
    team1 VARCHAR(100),
    team2 VARCHAR(100),
    status VARCHAR(100),
    match_desc VARCHAR(200)
);

SELECT * FROM matches;

SELECT team1, team2, status 
FROM matches;

SELECT COUNT(*) AS total_matches 

FROM matches;

SELECT status, COUNT(*) 
FROM matches
GROUP BY status;

SELECT * 
FROM matches
WHERE team1 = 'India' OR team2 = 'India';

CREATE TABLE venues (
    venue_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(50),
    country VARCHAR(50)
);

SELECT m.team1, m.team2, v.name
FROM matches m
JOIN venues v ON m.match_id = v.venue_id;

SELECT team1, COUNT(*) AS matches_played
FROM matches
GROUP BY team1
ORDER BY matches_played DESC;

SELECT team1, COUNT(*) AS total,
RANK() OVER (ORDER BY COUNT(*) DESC) AS rank_pos
FROM matches
GROUP BY team1;


SELECT name, role
FROM players
WHERE country = 'India';

DESCRIBE matches;

SELECT COUNT(*) AS total_rows FROM matches;

SELECT * FROM matches LIMIT 10;

SELECT match_id, team1, team2, match_desc, status, match_date
FROM matches
ORDER BY match_date DESC;

ALTER TABLE matches 
ADD match_date DATE;

DESCRIBE matches;


SELECT match_id, match_date FROM matches;

SELECT match_id, team1, team2, match_desc, status, match_date
FROM matches
ORDER BY match_date DESC;

SELECT COUNT(*) AS total_matches
FROM matches;

SELECT status, COUNT(*) AS cnt
FROM matches
GROUP BY status
ORDER BY cnt DESC;

SELECT *
FROM matches
WHERE team1 = 'India' OR team2 = 'India'
ORDER BY match_date DESC;

SELECT *
FROM matches
WHERE match_date >= CURDATE() - INTERVAL 30 DAY
ORDER BY match_date DESC;

SELECT team, COUNT(*) AS appearances
FROM (
    SELECT team1 AS team FROM matches
    UNION ALL
    SELECT team2 AS team FROM matches
) t
GROUP BY team
ORDER BY appearances DESC;

SELECT 
    LEAST(team1, team2) AS team_a,
    GREATEST(team1, team2) AS team_b,
    COUNT(*) AS matches_played
FROM matches
GROUP BY team_a, team_b
ORDER BY matches_played DESC;


SELECT match_date, COUNT(*) AS matches_count
FROM matches
WHERE match_date IS NOT NULL
GROUP BY match_date
ORDER BY match_date DESC;

SELECT *
FROM (
    SELECT 
        m.*,
        ROW_NUMBER() OVER (PARTITION BY team ORDER BY match_date DESC) AS rn
    FROM (
        SELECT match_id, team1 AS team, team2, match_date, status FROM matches
        UNION ALL
        SELECT match_id, team2 AS team, team1, match_date, status FROM matches
    ) m
) x
WHERE rn = 1;


SELECT team, appearances,
RANK() OVER (ORDER BY appearances DESC) AS rank_pos
FROM (
    SELECT team, COUNT(*) AS appearances
    FROM (
        SELECT team1 AS team FROM matches
        UNION ALL
        SELECT team2 AS team FROM matches
    ) t
    GROUP BY team
) s;

ALTER TABLE matches 
ADD winner VARCHAR(100),
ADD venue VARCHAR(150),
ADD format VARCHAR(20);


SELECT winner, COUNT(*) AS wins
FROM matches
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY wins DESC;

SELECT format, winner, COUNT(*) AS wins
FROM matches
WHERE winner IS NOT NULL
GROUP BY format, winner
ORDER BY format, wins DESC;


SELECT venue, COUNT(*) AS matches_hosted
FROM matches
WHERE venue IS NOT NULL
GROUP BY venue
ORDER BY matches_hosted DESC;


SELECT 
    CASE WHEN venue LIKE CONCAT('%', team1, '%') THEN 'team1_home'
         WHEN venue LIKE CONCAT('%', team2, '%') THEN 'team2_home'
         ELSE 'neutral' END AS home_type,
    COUNT(*) AS cnt
FROM matches
GROUP BY home_type;


SELECT match_date,
COUNT(*) OVER (
    ORDER BY match_date 
    ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
) AS rolling_7day
FROM (
    SELECT DISTINCT match_date FROM matches WHERE match_date IS NOT NULL
) d
ORDER BY match_date;


SELECT 
    team_a, team_b,
    SUM(CASE WHEN winner = team_a THEN 1 ELSE 0 END) AS a_wins,
    SUM(CASE WHEN winner = team_b THEN 1 ELSE 0 END) AS b_wins,
    COUNT(*) AS total,
    ROUND(100 * SUM(CASE WHEN winner = team_a THEN 1 ELSE 0 END) / COUNT(*), 2) AS a_win_pct
FROM (
    SELECT 
        LEAST(team1, team2) AS team_a,
        GREATEST(team1, team2) AS team_b,
        winner
    FROM matches
    WHERE winner IS NOT NULL
) t
GROUP BY team_a, team_b
HAVING COUNT(*) >= 3
ORDER BY total DESC;


SELECT team, status, COUNT(*) AS cnt
FROM (
    SELECT team1 AS team, status FROM matches
    UNION ALL
    SELECT team2 AS team, status FROM matches
) t
GROUP BY team, status
ORDER BY team, cnt DESC;


SELECT match_desc, COUNT(*) AS cnt
FROM matches
GROUP BY match_desc
ORDER BY cnt DESC;


SELECT MAX(match_date) AS latest_date FROM matches;

