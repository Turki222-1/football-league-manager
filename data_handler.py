
import csv
import json
import os

from league import validate_score


def load_csv(filename):
    
    results = []
    warnings = []

    if not os.path.exists(filename):
        warnings.append(filename + " not found. Start with empty league.")
        return results, warnings

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)     

            for line_number, row in enumerate(reader, start=2):
                if len(row) != 4:
                    warnings.append("Line " + str(line_number) + " skipped: needed 4 values.")
                    continue
                try:
                    home = row[0].strip()
                    home_goals = validate_score(row[1])
                    away_goals = validate_score(row[2])
                    away = row[3].strip()
                    if home == "" or away == "":
                        raise ValueError("Team name is missing.")
                    results.append((home, home_goals, away_goals, away))
                except ValueError as error:
                    warnings.append("Line " + str(line_number) + " skipped: " + str(error))
    except OSError:
        warnings.append("Could not read " + filename + ".")

    return results, warnings


def save_season(filename, teams, matches):

    data = {"teams": teams, "matches": [list(match) for match in matches]}
    try:
        with open(filename, "w") as file:
            json.dump(data, file, indent=2)
        return True
    except OSError:
        return False


def load_season(filename):
    
    try:
        with open(filename, "r") as file:
            data = json.load(file)
        teams = data["teams"]
        # JSON has no tuples so turn each match back into tuple
        matches = [tuple(match) for match in data["matches"]]
    except FileNotFoundError:
        raise ValueError("No saved season found.")
    except (json.JSONDecodeError, KeyError, TypeError):
        raise ValueError("The saved season file is damaged.")

    return teams, matches


def export_report(filename, table):

    try:
        with open(filename, "w") as file:
            file.write("Pos Team        P  W  D  L  GF GA  GD Pts\n")
            for position, team in enumerate(table, start=1):
                file.write("{:<3} {:<10} {:>2} {:>2} {:>2} {:>2} {:>3} {:>2} {:>+3} {:>3}\n".format(
                    position, team["name"], team["played"], team["won"], team["drawn"],
                    team["lost"], team["goals_for"], team["goals_against"],
                    team["goal_difference"], team["points"]))
        return True
    except OSError:
        return False
