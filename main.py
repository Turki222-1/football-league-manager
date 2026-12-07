
# Football League Manager: IY499 Practical Programming Assignment
# This is the starting point of program.

from data_handler import load_csv
from league import add_match, build_table
from gui import create_window

def print_table(table):

    print("Pos Team        P  W  D  L  GF GA  GD Pts")
    for position, team in enumerate(table, start=1):
        print("{:<3} {:<10} {:>2} {:>2} {:>2} {:>2} {:>3} {:>2} {:>+3} {:>3}".format(
            position, team["name"], team["played"], team["won"], team["drawn"],
            team["lost"], team["goals_for"], team["goals_against"],
            team["goal_difference"], team["points"]))


def main():
    
    print("Football League Manager")

    teams = {}      
    matches = []    

    results, warnings = load_csv("results.csv")
    for warning in warnings:
        print("Warning:", warning)

    for home, home_goals, away_goals, away in results:
        add_match(teams, matches, home, home_goals, away_goals, away)

    print(len(matches), "matches loaded.")
    print_table(build_table(teams))


    window = create_window(teams, matches)
    window.mainloop()



if __name__ == "__main__":
    main()
