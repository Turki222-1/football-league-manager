# charts.py
# Functions that draw charts with matplotlib.

import matplotlib.pyplot as plt


def points_chart(table):
    """Draw a bar chart of points for every team."""
    names = [team["name"] for team in table]
    points = [team["points"] for team in table]

    plt.figure("Points Chart")
    plt.bar(names, points, color="steelblue")
    plt.title("Points for every team")
    plt.xlabel("Team")
    plt.ylabel("Points")
    plt.show()


def form_chart(team_name, results):
    """Draw a line chart of one team's points over the season."""
    total = 0
    totals = []
    for home, home_goals, away_goals, away in results:
        if team_name == home:
            goals_for, goals_against = home_goals, away_goals
        elif team_name == away:
            goals_for, goals_against = away_goals, home_goals
        else:
            continue      # this match did not involve the team

        if goals_for > goals_against:
            total += 3
        elif goals_for == goals_against:
            total += 1
        totals.append(total)

    games = list(range(1, len(totals) + 1))

    plt.figure("Form Chart")
    plt.plot(games, totals, marker="o")
    plt.title(team_name + " - points over the season")
    plt.xlabel("Game number")
    plt.ylabel("Total points")
    plt.xticks(games)
    plt.show()
