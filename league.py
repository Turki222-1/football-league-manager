# league.py
from algorithms import merge_sort


def validate_score(value):
    """Check that score is whole number 0 or more."""
    try:
        score = int(str(value).strip())
    except ValueError:
        # int() fails on text like "abc" or "2.5"
        raise ValueError("Score must be whole number 0 or more.")

    if score < 0:
        raise ValueError("Score must be whole number 0 or more.")

    return score


def new_tm_sts():
    return {"played": 0, "won": 0, "drawn": 0, "lost": 0,
            "goals_for": 0, "goals_against": 0, "points": 0}


def update_team(teams, name, goals_f, goals_ag):
    
    # Add team to league if this is its first match
    if name not in teams:
        teams[name] = new_tm_sts()

    stats = teams[name]
    stats["played"] += 1
    stats["goals_for"] += goals_f
    stats["goals_against"] += goals_ag

    if goals_f > goals_ag:
        stats["won"] += 1
        stats["points"] += 3
    elif goals_f == goals_ag:
        stats["drawn"]+= 1
        stats["points"] += 1
    else:
        stats["lost"] += 1


def clean_tm_name(name):
    
    name = str(name).strip().title()
    if name == "":
        raise ValueError("Please fill in all boxes.")
    return name


def add_match(teams, matches, home, home_goals, away_goals, away):

    # Check everything first so nothing changes if input is wrong
    home = clean_tm_name(home)
    away = clean_tm_name(away)
    home_goals = validate_score(home_goals)
    away_goals = validate_score(away_goals)

    if home == away:
        raise ValueError("A team cannot play itself.")

    update_team(teams, home, home_goals, away_goals)
    update_team(teams, away, away_goals, home_goals)

    # A match is tuple because result should not change
    match = (home, home_goals, away_goals, away)
    matches.append(match)
    return match


def build_table(teams):
   
    table = []
    for name, stats in teams.items():
        row = dict(stats)
        row["name"] = name
        row["goal_difference"] = stats["goals_for"] - stats["goals_against"]
        table.append(row)

    return merge_sort(table)


def get_team_names(teams):
    
    return sorted(teams.keys())
