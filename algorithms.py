# algorithms.py



def ranks_higher(team_a, team_b):
        if team_a["points"] != team_b["points"]:
        return team_a["points"] > team_b["points"]
    if team_a["goal_difference"] != team_b["goal_difference"]:
        return team_a["goal_difference"] > team_b["goal_difference"]
    if team_a["goals_for"] != team_b["goals_for"]:
        return team_a["goals_for"] > team_b["goals_for"]
    return team_a["name"] < team_b["name"]


def merge_sort(team_list):
   
    # Base case: list with 0 or 1 team is already sorted
    if len(team_list) <= 1:
        return team_list

    # Recursive case: split list in half and sort each half
    middle = len(team_list)// 2
    left = merge_sort(team_list[:middle])
    right = merge_sort(team_list[middle:])

    # merge two sorted halves into one sorted list
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if ranks_higher(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # add whatever is left over in either half
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def binary_search(sorted_names, target):
    """Find a team name in an alphabetically sorted list. Return its index or -1."""
    # TODO: check middle item and cut list in half each step
    pass
