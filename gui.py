# gui.py
# The Tkinter window: league table, input boxes and buttons.

import tkinter as tk
from tkinter import ttk, messagebox

from league import add_match, build_table, get_team_names
from algorithms import binary_search
from data_handler import save_season, load_season, export_report
from charts import points_chart, form_chart
# Everything the buttons need to share is kept in this dictionary
app = {}


def create_window(teams, matches):
    """Create the main window with the table, input boxes and buttons."""
    app["teams"] = teams
    app["matches"] = matches

    window = tk.Tk()
    window.title("Football League Manager")
    app["window"] = window

    # League table (a ttk Treeview shows rows and columns)
    columns = ("pos", "team", "p", "w", "d", "l", "gf", "ga", "gd", "pts")
    headings = ("Pos", "Team", "P", "W", "D", "L", "GF", "GA", "GD", "Pts")
    tree = ttk.Treeview(window, columns=columns, show="headings", height=10)
    for column, heading in zip(columns, headings):
        tree.heading(column, text=heading)
        tree.column(column, width=120 if column == "team" else 45, anchor="center")
    tree.grid(row=0, column=0, columnspan=6, padx=10, pady=10)
    app["tree"] = tree

    # Input boxes for a new result: Home [ ] [ ] - [ ] Away [ ]
    tk.Label(window, text="Home team").grid(row=1, column=0)
    tk.Label(window, text="Home goals").grid(row=1, column=1)
    tk.Label(window, text="Away goals").grid(row=1, column=2)
    tk.Label(window, text="Away team").grid(row=1, column=3)
    app["home"] = tk.Entry(window, width=15)
    app["home_goals"] = tk.Entry(window, width=6)
    app["away_goals"] = tk.Entry(window, width=6)
    app["away"] = tk.Entry(window, width=15)
    app["home"].grid(row=2, column=0, padx=5)
    app["home_goals"].grid(row=2, column=1, padx=5)
    app["away_goals"].grid(row=2, column=2, padx=5)
    app["away"].grid(row=2, column=3, padx=5)
    tk.Button(window, text="Add Result", command=on_add_click).grid(row=2, column=4, padx=5)

    # Search box
    tk.Label(window, text="Search team").grid(row=3, column=0, pady=10)
    app["search"] = tk.Entry(window, width=15)
    app["search"].grid(row=3, column=1, columnspan=2)
    tk.Button(window, text="Search", command=on_search_click).grid(row=3, column=3)
    tk.Button(window, text="Form Chart", command=on_form_chart_click).grid(row=3, column=4)

    # Bottom row of buttons
    tk.Button(window, text="Save Season", command=on_save_click).grid(row=4, column=0, pady=10)
    tk.Button(window, text="Load Season", command=on_load_click).grid(row=4, column=1)
    tk.Button(window, text="Export Report", command=on_export_click).grid(row=4, column=2)
    tk.Button(window, text="Points Chart", command=on_points_chart_click).grid(row=4, column=3)

    refresh_table(tree, build_table(teams))
    return window


def refresh_table(tree, table):
    """Clear the table on screen and show the latest league table."""
    for row in tree.get_children():
        tree.delete(row)

    for position, team in enumerate(table, start=1):
        goal_difference = "{:+d}".format(team["goal_difference"])
        tree.insert("", "end", values=(position, team["name"], team["played"],
                                       team["won"], team["drawn"], team["lost"],
                                       team["goals_for"], team["goals_against"],
                                       goal_difference, team["points"]))


def on_add_click():
    """Run when the Add Result button is clicked."""
    home = app["home"].get()
    home_goals = app["home_goals"].get()
    away_goals = app["away_goals"].get()
    away = app["away"].get()

    if home.strip() == "" or away.strip() == "" or home_goals.strip() == "" or away_goals.strip() == "":
        messagebox.showerror("Error", "Please fill in all boxes.")
        return

    try:
        match = add_match(app["teams"], app["matches"], home, home_goals, away_goals, away)
    except ValueError as error:
        messagebox.showerror("Error", str(error))
        return

    refresh_table(app["tree"], build_table(app["teams"]))
    # Clear the boxes ready for the next result
    for box in ("home", "home_goals", "away_goals", "away"):
        app[box].delete(0, tk.END)
    messagebox.showinfo("Result added", "{} {} - {} {}".format(*match))

def on_search_click():
    """Run when the Search button is clicked."""
    target = app["search"].get()
    if target.strip() == "":
        messagebox.showerror("Error", "Please type a team name.")
        return

    names = get_team_names(app["teams"])
    index = binary_search(names, target)
    if index == -1:
        messagebox.showinfo("Search", "Team not found.")
        return

    name = names[index]
    stats = app["teams"][name]
    messagebox.showinfo("Search", "{}: Played {}, Won {}, Drawn {}, Lost {}, Points {}".format(
        name, stats["played"], stats["won"], stats["drawn"], stats["lost"], stats["points"]))

def on_save_click():
    """Run when the Save Season button is clicked."""
    if save_season("season.json", app["teams"], app["matches"]):
        messagebox.showinfo("Saved", "Season saved to season.json")
    else:
        messagebox.showerror("Error", "Could not save the season.")


def on_load_click():
    """Run when the Load Season button is clicked."""
    try:
        teams, matches = load_season("season.json")
    except ValueError as error:
        messagebox.showerror("Error", str(error))
        return

    # Change the existing dictionary and list so every function sees the new data
    app["teams"].clear()
    app["teams"].update(teams)
    app["matches"].clear()
    app["matches"].extend(matches)
    refresh_table(app["tree"], build_table(app["teams"]))
    messagebox.showinfo("Loaded", "Season loaded from season.json")


def on_export_click():
    """Run when the Export Report button is clicked."""
    if export_report("league_report.txt", build_table(app["teams"])):
        messagebox.showinfo("Exported", "Table saved to league_report.txt")
    else:
        messagebox.showerror("Error", "Could not write the report.")


def on_points_chart_click():
    """Run when the Points Chart button is clicked."""
    table = build_table(app["teams"])
    if len(table) == 0:
        messagebox.showerror("Error", "There are no teams yet.")
        return
    points_chart(table)


def on_form_chart_click():
    """Run when the Form Chart button is clicked (uses the name in the search box)."""
    names = get_team_names(app["teams"])
    index = binary_search(names, app["search"].get())
    if index == -1:
        messagebox.showerror("Error", "Type a team name in the search box first.")
        return
    form_chart(names[index], app["matches"])
