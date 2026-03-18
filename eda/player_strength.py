import pandas as pd

def calculate_team_strength(players_df, team):

    team_players = players_df[players_df["team"] == team]

    batting_score = (
        team_players["batting_avg"].mean() +
        team_players["strike_rate"].mean()/10
    )

    bowling_score = (
        team_players["wickets"].sum()/10 -
        team_players["economy"].mean()
    )

    total_strength = batting_score + bowling_score

    return total_strength