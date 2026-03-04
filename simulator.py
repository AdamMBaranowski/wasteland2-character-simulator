# simulator.py
from character_classes import CHARACTER_CLASSES

ATTRIBUTES = ["COO", "LCK", "AWA", "STR", "SPD", "INT", "CHA"]
MIN_STAT = 1
MAX_STAT = 10
TOTAL_POINTS = 28

# -----------------------
# Derived stat functions
# -----------------------
def derived_AP(stats):
    ap = 3
    coo_bonus = stats[0] // 2
    action_three_bonus = (stats[3] + stats[4] + stats[5]) // 4
    
    return ap + coo_bonus + action_three_bonus
    
def derived_RHB(stats):
    return stats[0]

def derived_CC(stats):
    return stats[1]

def derived_CI(stats):
    ci = 5
    return ci + stats[2] + (stats[4] // 2)

def derived_CtE(stats):
    return (stats[1] //2) + (stats[2] // 2) + stats[4] 

def derived_SP_PL(stats):
    sp = 2
    int_ = stats[5]
    if int_ == 4: return sp + 1
    if int_ == 8: return sp + 2
    if int_ == 10: return sp + 3
    return sp

def derived_CON(stats):
    con = 14
    return con + 3 * stats[3]

def derived_CS(stats):
    cs = 1.3 + 0.1 * stats[4]
    if stats[4] >= 6:
        cs += 0.1
    return cs

def derived_CW(stats):
    return 45 + 12 * stats[3]

def derived_CON_PL(stats):
    return 7 + stats[3] // 2

def derived_ROV(stats):
    return 25 + stats[2] // 2

def derived_LR(stats):
    return 2 * (stats[6] - 1)

def derived_XP_B(stats):
    return 5 + 5 * stats[6]

def derived_MCM(stats):
    return 0 + 0.1 * stats[3]

# Map derived stats to function
DERIVED_FUNCS = {
    "AP": derived_AP,
    "RHB": derived_RHB,
    "CC": derived_CC,
    "CI": derived_CI,
    "CTE": derived_CtE,
    "SP_PL": derived_SP_PL,
    "CON": derived_CON,
    "CS": derived_CS,
    "CW": derived_CW,
    "CON_PL": derived_CON_PL,
    "ROV": derived_ROV,
    "LR": derived_LR,
    "XP_B": derived_XP_B,
    "MCM": derived_MCM
}

# -----------------------
# Backtracking function
# -----------------------
def backtrack(index, stats, current_sum, requirements, valid_builds):
    """
    Recursive function to generate all valid builds that satisfy requirements.
    """
    remaining_attrs = len(ATTRIBUTES) - index
    remaining_points = TOTAL_POINTS - current_sum

    # Bounds pruning
    if remaining_points < MIN_STAT * remaining_attrs: 
        return
    if remaining_points > MAX_STAT * remaining_attrs: 
        return

    # Finished all attributes — check requirements
    if index == len(ATTRIBUTES):
        for stat_name, min_val in requirements.items():
            if stat_name in DERIVED_FUNCS:
                if DERIVED_FUNCS[stat_name](stats) < min_val:
                    return
            elif stat_name in ATTRIBUTES:
                attr_index = ATTRIBUTES.index(stat_name)
                if stats[attr_index] < min_val:
                    return
            else:
                raise ValueError(f"Unknown stat in requirements: {stat_name}")
        # Build is valid, save it
        valid_builds.append(stats.copy())
        return

    # Try all possible values for current attribute
    max_assignable = min(MAX_STAT, remaining_points)
    for value in range(MIN_STAT, max_assignable + 1):
        stats.append(value)
        backtrack(index + 1, stats, current_sum + value, requirements, valid_builds)
        stats.pop()
