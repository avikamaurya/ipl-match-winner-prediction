import sqlite3

conn = sqlite3.connect("ipl.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS matches(
    id INTEGER PRIMARY KEY,
    team1 TEXT,
    team2 TEXT,
    venue TEXT,
    toss_winner TEXT,
    winner TEXT,
    season INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS players(
    id INTEGER PRIMARY KEY,
    player_name TEXT,
    team TEXT,
    batting_avg REAL,
    strike_rate REAL,
    wickets INTEGER,
    economy REAL
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")