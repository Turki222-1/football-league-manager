# algorithms.py
# My own sorting and searching algorithms: merge sort and binary search.


def ranks_higher(team_a, team_b):
    """Return True if team_a should be above team_b in table. Order: points, then goal difference, then goals scored then name A-Z."""
    if team_a["points"] != team_b["points"]:
        return team_a["points"] >team_b["points"]
    
    if team_a["goal_difference"] != team_b["goal_difference"]:
        return team_a["goal_difference"]> team_b["goal_difference"]
    
    if team_a["goals_for"] !=team_b["goals_for"]:
        return team_a["goals_for"] > team_b["goals_for"]
    
    return team_a["name"] <team_b["name"]


def merge_sort(team_list):
    """Sort teams with recursive merge sort then best team first."""
    # Base case: list with 0 or 1 team is already sorted
    if len(team_list) <= 1:
        return team_list

    # Recursive case: split list in half and sort each half
    middle = len(team_list)// 2
    left = merge_sort(team_list[:middle])
    right = merge_sort(team_list[middle:])

    # Merge two sorted halves into one sorted list
    merged= []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if ranks_higher(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Add whatever is left over in either half
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def binary_search(sorted_names, target):
    """find name in A-Z sorted list and return its index or -1 if not found."""
    target = target.strip().lower()
    low = 0
    high = len(sorted_names) - 1

    while low <= high:
        middle = (low + high) // 2
        middle_name = sorted_names[middle].lower()

        if middle_name == target:
            return middle
        elif middle_name < target:
            low = middle + 1       
        else:
            high = middle - 1      

    return -1
