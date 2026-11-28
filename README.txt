FOOTBALL LEAGUE MANAGER

GitHub Repository URL:
The source code for this project is available on GitHub: https://github.com/Turki222-1/football-league-manager

Identification:
- Name: Turki Bandar R Alkhammash
- P-number: P490310
- Course code: IY499

Declaration of Own Work:
I confirmed that this assignment is my own work.
Where I have referred to online sources then I have provided comments detailing reference and included link to source.

Introduction:
Football League Manager is Python program with Tkinter window. It read football match
results from a CSV file and makes league table. The table showed each team's games played,
wins, draws, losses, goals scored, goals conceded, goal difference and points. A win gave
3 points, a draw gives 1 point and loss gives 0 points.

The table is sorted by points then goal difference then goals scored by using my own merge
sort. The user can search for team by name, by using my own binary search and see its stats.

The user can also add new match results in window. The program checked every input, for
example score must be whole number 0 or more and team cannot play itself. If something
is wrong, a clear error message is shown and program kept running.

The season can be saved to JSON file and loaded again later so no data is lost when the
program closes. The league table can also be exported to text report. Charts made with
matplotlib showed points of every team and the form of one team over the season.

The main functionality of the app includes:
1) Load match results from results.csv
2) Build and sort the league table
3) Add new match results with input checks
4) Search for a team
5) Save and load the season (season.json)
6) Export the table to a text file
7) Points and form charts

Installation:
To run the app locally:
1. Make sure Python 3 is installed.
2. Install the required library:
   pip install -r requirements.txt
   or install it yourself:
   pip install matplotlib

How to Run the App:
1. Open a terminal or command prompt in the project folder.
2. Run the main script:
   python main.py

Libraries Used:
1) tkinter    - the window, table, buttons and pop-up messages (built into Python)
2) csv        - reading match results from results.csv (built into Python)
3) json       - saving and loading the season (built into Python)
4) os         - checking if file exists (built into Python)
5) matplotlib - drawing the charts (needs to be installed)

Project Structure:
football-league-manager/
|-- main.py            # Starts the program
|-- data_handler.py    # Reading and writing files
|-- league.py          # League rules and the league table
|-- algorithms.py      # Merge sort and binary search
|-- charts.py          # matplotlib charts
|-- gui.py             # Tkinter window
|-- results.csv        # Sample match results
|-- requirements.txt   # Libraries to install
|-- README.txt         # Project documentation

Development and Testing:
To be completed as project is built.

References:
Any code taken from online sources will be listed here and commented in code.
