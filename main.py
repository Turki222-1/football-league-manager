# main.py
# Football League Manager: IY499 Practical Programming Assignment
# This is starting point of the program.

from data_handler import load_csv
from league import add_match, build_table
from gui import create_window


def print_table(table):
    """Print the league table in the terminal (used for testing)."""
    print("Pos Team        P  W  D  L  GF GA  GD Pts")
    for position, team in enumerate(table, start=1):
        print("{:<3} {:<10} {:>2} {:>2} {:>2} {:>2} {:>3} {:>2} {:>+3} {:>3}".format(
            position, team["name"], team["played"], team["won"], team["drawn"],
            team["lost"], team["goals_for"], team["goals_against"],
            team["goal_difference"], team["points"]))


def main():
    """Load the results, build the table and open the window."""
    print("Football League Manager")

    teams = {}      
    matches = []    

    # Read results.csv and show any lines that were skipped
    results, warnings = load_csv("results.csv")
    for warning in warnings:
        print("Warning:", warning)

    # Add every result. If one is still wrong then skip it instead of crashing.
    for home, home_goals, away_goals, away in results:
        try:
            add_match(teams, matches, home, home_goals, away_goals, away)
        except ValueError as error:
            print("Warning: result skipped:", error)

    print(len(matches), "matches loaded.")
    print_table(build_table(teams))

    # Open Tkinter window and keep it open until user closes it
    window = create_window(teams, matches)
    window.mainloop()


# Only run main() when this file is run directly
if __name__ == "__main__":
    main()
