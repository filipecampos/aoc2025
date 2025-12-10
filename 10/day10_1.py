import re
import itertools

def min_button_presses_iterative(indicator, buttons_list):
    n = len(indicator)
    m = len(buttons_list)
    target = [1 if c == '#' else 0 for c in indicator]
    min_presses = float('inf')
    for presses in itertools.product([0, 1], repeat=m):
        state = [0] * n
        for btn_idx, pressed in enumerate(presses):
            if pressed:
                for pos in buttons_list[btn_idx]:
                    state[pos] ^= 1  # Toggle position
        if state == target:
            min_presses = min(min_presses, sum(presses))
    return min_presses if min_presses != float('inf') else float('inf')

def get_button_presses_aux(presses, param, indicator, buttons_list):
    if param == indicator:
        return presses

    min_presses = float('inf')
    for i, button in enumerate(buttons_list):
        new_param = list(param)
        for pos in button:
            new_param[pos] = '#' if new_param[pos] == '.' else '.'
        new_param_str = ''.join(new_param)
        new_buttons = buttons_list[:i] + buttons_list[i+1:]
        new_presses = get_button_presses_aux(presses + 1, new_param_str, indicator, new_buttons)
        min_presses = min(min_presses, new_presses)

    return min_presses


def get_button_presses(indicator, buttons_list):
    return get_button_presses_aux(0, '.' * len(indicator), indicator, buttons_list)

def main(filename):
    total_minimum_button_presses = 0
    indicators = []
    buttons = []
    # joltages = []
    with open(filename, 'r') as f:
        for line in f:
            indicator_match = re.search(r'\[([^\]]+)\]', line)
            button_matches = re.findall(r'\(([^)]+)\)', line)
            # joltage_match = re.search(r'\{([^\}]+)\}', line)

            if indicator_match:
                indicators.append(indicator_match.group(1))
            if button_matches:
                new_buttons = [list(map(int, btn.split(','))) for btn in button_matches]
                buttons.append(new_buttons)
            # if joltage_match:
            #     joltage_list = [int(x) for x in joltage_match.group(1).split(',')]
            #     joltages.append(joltage_list)

    # print("indicators:", indicators)
    # print("buttons:", buttons)
    # print("joltages:", joltages)

    print("Calculating minimum button presses for each indicator...")
    for i in range(len(indicators)):
        indicator = indicators[i]
        button_set = buttons[i]
        # min_presses = get_button_presses(indicator, button_set)
        min_presses = min_button_presses_iterative(indicator, button_set)
        print(f"Indicator: {indicator}, Minimum Button Presses: {min_presses}")
        total_minimum_button_presses += min_presses
    print("Total Minimum Button Presses:", total_minimum_button_presses)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day10_1.py <filename>")
    else:
        main(sys.argv[1])