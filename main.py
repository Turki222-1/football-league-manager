# main.py
# Football League Manager: IY499 Practical Programming Assignment
# This is starting point of the program.

from data_handler import load_csv
from league import add_match, build_table, format_table
from gui import create_window


def print_table(table):
    """Print league table in terminal"""
    for line in format_table(table):
        print(line)


def main():
    """Load results, build table and open window."""
    print("Football League Manager")

    teams = {}      
    matches =[]    

    # read results.csv and show any lines that were skipped
    results, warnings =load_csv("results.csv")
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


    window = create_window(teams, matches)
    window.mainloop()



if __name__ == "__main__":
    main()
