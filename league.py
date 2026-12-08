# league.py
# League rules: checking inputs, adding matches and updating team stats and building league table.

from algorithms import merge_sort


def validate_score(value):
    """check that score is whole number 0 or more and return it as int."""
    try:
        score =int(str(value).strip())
    except ValueError:
        # int() fails on text like "abc" or "2.5"
        raise ValueError("Score must be whole number 0 or more.")

    if score <0:
        raise ValueError("Score must be whole number 0 or more.")

    return score


def new_team_stats():
    """Return new stats dictionary for team with every value at 0."""
    return {"played": 0, "won": 0, "drawn": 0, "lost": 0,"goals_for": 0, "goals_against": 0, "points": 0}


def update_team(teams, name, goals_for, goals_against):
    """Update one team's stats after match."""
    # Add team to league if this is its first match
    if name not in teams:
        teams[name] = new_team_stats()

    stats = teams[name]
    stats["played"] += 1
    stats["goals_for"] += goals_for
    stats["goals_against"] += goals_against

    if goals_for> goals_against:
        stats["won"] += 1
        stats["points"] += 3
        
    elif goals_for == goals_against:
        stats["drawn"] += 1
        stats["points"]+= 1

    else:
        stats["lost"]+= 1


def clean_team_name(name):
    """Remove extra spaces and use capital letters"""
    name = str(name).strip().title()
    if name == "":
        raise ValueError("Please fill in all boxes.")
    return name


def add_match(teams, matches, home, home_goals, away_goals, away):
    """Check new result, update both teams and store match."""
    # Check everything first so nothing changes if input is wrong
    home =clean_team_name(home)
    away =clean_team_name(away)
    home_goals= validate_score(home_goals)
    away_goals= validate_score(away_goals)

    if home == away:
        raise ValueError("A team cannot play itself.")

    update_team(teams, home, home_goals, away_goals)
    update_team(teams, away, away_goals, home_goals)

    # A match is tuple because result should not change
    match = (home, home_goals, away_goals, away)
    matches.append(match)
    return match


def build_table(teams):
    """Return league table as list of team rows sorted with merge sort."""
    table = []
    for name, stats in teams.items():
        row = dict(stats)          
        row["name"] = name
        row["goal_difference"] = stats["goals_for"] -stats["goals_against"]
        table.append(row)

    return merge_sort(table)


def get_team_names(teams):
    """return all team names in A-Z order."""
    return sorted(teams.keys())


def format_table(table):
    """Return league table as list of text lines with neat columns. Used by both print_table and export_report."""
    # The team column is as wide as longest name so long names fit
    width = len("Team")
    for team in table:
        if len(team["name"])> width:
            width = len(team["name"])

    layout = "{:<3} {:<" + str(width) + "} {:>2} {:>2} {:>2} {:>2} {:>3} {:>3} {:>4} {:>3}"
    lines =[layout.format("Pos", "Team", "P", "W", "D", "L", "GF", "GA", "GD", "Pts")]
    for position, team in enumerate(table, start=1):
        goal_difference = "{:+d}".format(team["goal_difference"])
        lines.append(layout.format(position, team["name"], team["played"], team["won"],team["drawn"], team["lost"], team["goals_for"],team["goals_against"], goal_difference, team["points"]))
    return lines
