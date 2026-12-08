# data_handler.py
# Reading and writing files: results.csv, season.json and text report.

import csv
import json
import os

from league import validate_score, new_team_stats


def load_csv(filename):
    """Read match results from CSV file. Return tuple."""
    results = []
    warnings = []

    if not os.path.exists(filename):
        warnings.append(filename + " not found. Starting with empty league.")
        return results, warnings

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)     

            # Line 1 is header so match lines start at 2
            for line_number, row in enumerate(reader, start=2):
                if len(row) != 4:
                    warnings.append("Line " + str(line_number) + " skipped: it need 4 values.")
                    continue
                try:
                    home = row[0].strip()
                    home_goals = validate_score(row[1])
                    away_goals = validate_score(row[2])
                    away = row[3].strip()
                    if home == "" or away == "":
                        raise ValueError("Team name is missing.")
                    # Same check as add_match so bad row cannot crash the program
                    if home.lower() == away.lower():
                        raise ValueError("A team cannot play itself.")
                    results.append((home, home_goals, away_goals, away))
                except ValueError as error:
                    warnings.append("Line " + str(line_number) + " skipped: " + str(error))
    except OSError:
        warnings.append("Could not read " + filename + ".")

    return results, warnings


def save_season(filename, teams, matches):
    """Save whole season to JSON file. Return True if it worked."""
    data = {"teams": teams, "matches": [list(match) for match in matches]}
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
        return True
    except OSError:
        return False


def check_season_shape(teams, matches):
    """Return True if loaded teams and match have right shape."""
    if not isinstance(teams, dict) or not isinstance(matches, list):
        return False

    # Every team must be dictionary with all stats as whole numbers
    for stats in teams.values():
        if not isinstance(stats, dict):
            return False
        for key in new_team_stats():
            if not isinstance(stats.get(key), int):
                return False

    # Every match must have 4 values: name, goals, goals and name
    for match in matches:
        if not isinstance(match, list) or len(match) != 4:
            return False
        
        if not isinstance(match[1], int) or not isinstance(match[2], int):
            return False

    return True


def load_season(filename):
    """Load saved season from JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        teams = data["teams"]
        matches = data["matches"]
    except FileNotFoundError:
        raise ValueError("No saved season found.")
    except (json.JSONDecodeError, KeyError, TypeError):
        raise ValueError("The saved season file is damaged.")

    # Valid JSON can still be wrong shape e.g. "teams" saved as text
    if not check_season_shape(teams, matches):
        raise ValueError("The saved season file is damaged.")

    # JSON has no tuples so turn each match back into tuple
    matches = [tuple(match) for match in matches]
    return teams, matches


def export_report(filename, table):
    """Write league table to plain text file. Return True if it worked."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("Pos Team        P  W  D  L  GF GA  GD Pts\n")
            for position, team in enumerate(table, start=1):
                file.write("{:<3} {:<10} {:>2} {:>2} {:>2} {:>2} {:>3} {:>2} {:>+3} {:>3}\n".format(
                    position, team["name"], team["played"], team["won"], team["drawn"],
                    team["lost"], team["goals_for"], team["goals_against"],
                    team["goal_difference"], team["points"]))
        return True
    except OSError:
        return False
