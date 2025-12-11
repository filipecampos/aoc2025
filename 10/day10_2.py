import re
import itertools
import numpy as np
from scipy.optimize import linprog
import pulp

def min_button_presses_pulp(joltages, buttons_list):
    n = len(joltages)
    m = len(buttons_list)
    prob = pulp.LpProblem("MinButtonPresses", pulp.LpMinimize)
    x = [pulp.LpVariable(f"x_{j}", lowBound=0, cat="Integer") for j in range(m)]
    # Objective: minimize total presses
    prob += pulp.lpSum(x)
    # Constraints: sum of button effects equals joltages
    for i in range(n):
        prob += pulp.lpSum(x[j] if i in buttons_list[j] else 0 for j in range(m)) == joltages[i]
    prob.solve()
    if pulp.LpStatus[prob.status] == "Optimal":
        return int(sum(pulp.value(xj) for xj in x))
    return float('inf')

def min_button_presses_matrix(joltages, buttons_list):
    n = len(joltages)
    m = len(buttons_list)
    A = np.zeros((n, m), dtype=int)
    for j, btn in enumerate(buttons_list):
        for i in btn:
            A[i, j] += 1
    b = np.array(joltages)
    # Solve Ax = b for integer x >= 0
    # Use least squares, then round and check validity
    x, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
    x = np.round(x).astype(int)
    if np.any(x < 0):
        return float('inf')
    if np.all(A @ x == b):
        return np.sum(x)
    return float('inf')

def min_button_presses_ilp(joltages, buttons_list):
    n = len(joltages)
    m = len(buttons_list)
    A = np.zeros((n, m), dtype=int)
    for j, btn in enumerate(buttons_list):
        for i in btn:
            A[i, j] += 1
    b = np.array(joltages)
    c = np.ones(m)  # Minimize total presses
    bounds = [(0, None)] * m  # x_j >= 0
    res = linprog(c, A_eq=A, b_eq=b, bounds=bounds, method='highs', integrality=list(range(m)))
    if res.success:
        return int(np.sum(np.round(res.x)))
    return float('inf')

def min_button_presses_iterative(joltages, buttons_list):
    n = len(joltages)
    m = len(buttons_list)
    min_presses = float('inf')
    for presses in itertools.product(range(max(joltages)+1), repeat=m):
        target = [0] * n
        for btn_idx, press_count in enumerate(presses):
            for pos in buttons_list[btn_idx]:
                target[pos] += press_count
        if target == joltages:
            min_presses = min(min_presses, sum(presses))
    return min_presses if min_presses != float('inf') else float('inf')

def get_button_presses_aux(presses, current_joltages, joltages, buttons_list):
    if current_joltages == joltages:
        return presses

    print("Current joltages:", current_joltages, "Target joltages:", joltages, "Presses so far:", presses)
    min_presses = float('inf')
    for button in buttons_list:
        for pos in button:
            current_joltages[pos] += 1
            if current_joltages[pos] > joltages[pos]:
                return float('inf')

        new_presses = get_button_presses_aux(presses + 1, current_joltages, joltages, buttons_list)
        min_presses = min(min_presses, new_presses)

    return min_presses

def get_button_presses(joltages, buttons_list):
    return get_button_presses_aux(0, [0] * len(joltages), joltages, buttons_list)

def main(filename):
    total_minimum_button_presses = 0
    indicators = []
    buttons = []
    joltages = []
    with open(filename, 'r') as f:
        for line in f:
            indicator_match = re.search(r'\[([^\]]+)\]', line)
            button_matches = re.findall(r'\(([^)]+)\)', line)
            joltage_match = re.search(r'\{([^\}]+)\}', line)

            if indicator_match:
                indicators.append(indicator_match.group(1))
            if button_matches:
                new_buttons = [list(map(int, btn.split(','))) for btn in button_matches]
                buttons.append(new_buttons)
            if joltage_match:
                joltage_list = [int(x) for x in joltage_match.group(1).split(',')]
                joltages.append(joltage_list)

    # print("indicators:", indicators)
    # print("buttons:", buttons)
    # print("joltages:", joltages)

    print("Calculating minimum button presses for each indicator...")
    for i in range(len(joltages)):
        joltage = joltages[i]
        button_set = buttons[i]
        # min_presses = get_button_presses(joltage, button_set)
        # min_presses = min_button_presses_iterative(joltage, button_set)
        # min_presses = min_button_presses_ilp(joltage, button_set)
        # min_presses = min_button_presses_matrix(joltage, button_set)
        min_presses = min_button_presses_pulp(joltage, button_set)
        print(f"Joltage: {joltage}, Minimum Button Presses: {min_presses}")
        total_minimum_button_presses += min_presses
    print("Total Minimum Button Presses:", total_minimum_button_presses)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day10_2.py <filename>")
    else:
        main(sys.argv[1])