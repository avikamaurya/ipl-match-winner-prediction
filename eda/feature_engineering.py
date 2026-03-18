import pandas as pd
from eda.player_strength import calculate_team_strength

def create_features(matches, players):

    teams = list(set(matches["team1"]).union(set(matches["team2"])))

    win_rate = {}

    for team in teams:

        total = len(matches[(matches["team1"]==team) | (matches["team2"]==team)])

        wins = len(matches[matches["winner"]==team])

        win_rate[team] = wins/total if total>0 else 0

    rows = []

    for _,row in matches.iterrows():

        t1 = row["team1"]
        t2 = row["team2"]

        t1_strength = calculate_team_strength(players,t1)
        t2_strength = calculate_team_strength(players,t2)

        rows.append([
            win_rate[t1],
            win_rate[t2],
            t1_strength,
            t2_strength,
            1 if row["winner"]==t1 else 0
        ])

    df = pd.DataFrame(rows,columns=[
        "team1_winrate",
        "team2_winrate",
        "team1_strength",
        "team2_strength",
        "result"
    ])

    return df