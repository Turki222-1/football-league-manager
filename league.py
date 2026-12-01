# league.py



def validate_score(value):
    """Check that score is whole number 0 or more."""
    try:
        score = int(str(value).strip())
    except ValueError:
        # int() fails on text like "abc" or "2.5"
        raise ValueError("Score must be whole number 0 or more.")

    if score < 0:
        raise ValueError("Score must be whole number 0 or more.")

    return score


def update_team(teams, name, goals_for, goals_against):
    
    # TODO: add played, won/drawn/lost, goals and points
    pass


def add_match(teams, matches, home, home_goals, away_goals, away):
        # TODO: check team is not playing itself then call update_team() twice
    pass


def build_table(teams):
        # TODO: use merge_sort() from algorithms.py
    pass
