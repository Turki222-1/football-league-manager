FOOTBALL LEAGUE MANAGER

GitHub Repository URL:
The source code for this project is available on GitHub: https://github.com/Turki222-1/football-league-manager

Identification:
Name: Turki Bandar R Alkhammash
P-number: P490310
Course code: IY499

Declaration of Own Work:
I confirmed that this assignment is my own work. Where I have referred to online sources, I have provided comments detailing reference and included link to the source.

Introduction:
Football League Manager is Python program with Tkinter window. It read football match
results from CSV file and makes league table. The table showed each team's games played,
wins, draws, losses, goals scored, goals conceded, goal difference and points. A win gave
3 points, draw gave 1 point and loss gave 0 points.

The table is sorted by points, then goal difference then goals scored, by using my own merge
sort. The user can search for team by name by using my own binary search and see its stats.

The user can also add new match results in window. The program checked every input. For
example, a score must be whole number 0 or more and team cannot play itself. If
something is wrong, clear error message is shown and program kept running.

The season can be saved to JSON file and loaded again later so no data is lost when
program closes. The league table can also be exported to text report. Charts made with
matplotlib showed points of every team and the form of one team over season.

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
1. Open terminal or command prompt in the project folder.
2. Run main script:
   python main.py
3. The league table open in window. To use it:
   - Add Result: type home team both scores and the away team then click Add Result
   - Search: type team name and click Search
   - Form Chart: type team name in the search box then click Form Chart
   - Points Chart: showed bar chart of every team's points
   - Save Season / Load Season: saved to and loads from season.json
   - Export Report: writes the table to league_report.txt

Libraries Used:
- tkinter    - the window, table, buttons and pop-up messages (built into Python)
- csv        - reading match results from results.csv (built into Python)
- json       - saving and loading the season (built into Python)
- os         - checking if file exists (built into Python)
- matplotlib - drawing charts (needs to be installed)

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
The program was planned first (feature list, functions and test plan) and then built in
small steps, with GitHub commit after each part worked. The league logic came first
(checking scores, updating teams, adding matches) then merge sort and binary search then
reading and saving files. The table was printed in terminal to check it was correct
before the Tkinter window and the charts were added. An indentation error in the sorting
code was found when running program and was fixed in its own commit.

After the draft, my tutor's feedback was used to improve program:
- A CSV row where team plays itself is now skipped with warning instead of crashing.
- A saved season file in wrong shape is now rejected with a clear message.
- All files are opened with UTF-8 so names with accents work on any computer.
- The table layout is written once (format_table) and used for both the terminal and the
  report and team column now fits long names.
- The form chart showed message if team has not played any games.
- Every function now has docstring and short names were changed to full words.

Each part was tested with normal, invalid and boundary inputs:

No. Test                         Input                          Result
1   Win gives 3 points           Arsenal 2 - 1 Chelsea          Arsenal +3, Chelsea +0 (pass)
2   Draw gives 1 point each      Arsenal 0 - 0 Everton          Both teams +1 (pass)
3   Score is not a number        Arsenal abc - 1 Chelsea        Error shown, nothing added (pass)
4   Negative score               Arsenal -2 - 1 Chelsea         Error shown, nothing added (pass)
5   Score with decimal           2.5                            Error shown, nothing added (pass)
6   Score of 0 (boundary)        0 - 0                          Accepted (pass)
7   Team plays itself            Arsenal 1 - 0 arsenal          "A team cannot play itself" (pass)
8   Empty box                    Home team left empty           "Please fill in all boxes" (pass)
9   Same points, different GD    Two teams on 9 points          Better goal difference higher (pass)
10  Search finds a team          Liverpool / liverpool          Stats shown for both (pass)
11  Search for a missing team    Barcelona                      "Team not found" (pass)
12  Bad line in results.csv      Line with a missing score      Line skipped with a warning (pass)
13  results.csv is missing       File deleted                   Starts with an empty league (pass)
14  Save and load                Save, add team, load again     Same table as when saved (pass)
15  season.json is missing       Load before saving             "No saved season found" (pass)
16  season.json is damaged       File with broken text          "The saved season file is damaged" (pass)
17  Team plays itself in CSV     Arsenal,2,2,arsenal            Line skipped with a warning (pass)
18  season.json wrong shape      "teams" saved as text          "The saved season file is damaged" (pass)
19  Long team name in report     Brighton And Hove Albion       Columns stay in line (pass)

References:
- Python documentation (csv, json, tkinter): https://docs.python.org/3/
- matplotlib documentation: https://matplotlib.org/stable/
- Claude (Anthropic) was used to help explain code.
