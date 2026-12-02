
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
    
    # TODO: write data with json.dump()
    pass


def load_season(filename):
    
    # TODO: read data with json.load()
    pass


def export_report(filename, table):
    
    # TODO: write one line per team
    pass
