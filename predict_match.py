import joblib
import pandas as pd
from player_strength import calculate_team_strength

model = joblib.load("ipl_model.pkl")

matches = pd.read_csv("ipl_matches.csv")
players = pd.read_csv("players.csv")

def win_rate(team):

    total = len(matches[(matches["team1"]==team) | (matches["team2"]==team)])
    wins = len(matches[matches["winner"]==team])

    return wins/total

def predict(team1,team2):

    t1_wr = win_rate(team1)
    t2_wr = win_rate(team2)

    t1_strength = calculate_team_strength(players,team1)
    t2_strength = calculate_team_strength(players,team2)

    features = pd.DataFrame([{
    "team1_winrate": t1_wr,
    "team2_winrate": t2_wr,
    "team1_strength": t1_strength,
    "team2_strength": t2_strength
    }])
    pred = model.predict(features)

    if pred[0]==1:
        return team1
    else:
        return team2