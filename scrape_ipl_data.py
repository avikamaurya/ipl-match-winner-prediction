import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.espncricinfo.com/series/ipl-2023-1345038/match-results"

response = requests.get(url)

soup = BeautifulSoup(response.text,"html.parser")

matches = []

cards = soup.find_all("div",class_="ds-p-4")

for card in cards:
    teams = card.find_all("p",class_="ds-text-tight-m")

    if len(teams) >= 2:
        team1 = teams[0].text
        team2 = teams[1].text

        result = card.find("span",class_="ds-text-tight-s")
        winner = result.text if result else "NA"

        matches.append([team1,team2,winner])

df = pd.DataFrame(matches,columns=["team1","team2","winner"])

df.to_csv("ipl_matches.csv",index=False)

print("Scraping Completed")