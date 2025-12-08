import copy

def process_beams(lines, j=0):
    if j >= len(lines) - 1:
        return [lines]

    results = []
    line = lines[j]
    for i in range(len(line)):
        if line[i] == 'S':
            if lines[j + 1][i] == '.':
                new_lines = copy.deepcopy(lines)
                new_lines[j + 1][i] = '|'
                results.extend(process_beams(new_lines, j + 1))
        elif line[i] == '^':
            if j > 0 and lines[j - 1][i] == '|':
                # Option 1: turn i-1 to '|'
                if i > 0 and lines[j + 1][i - 1] == '.':
                    new_lines = copy.deepcopy(lines)
                    new_lines[j + 1][i - 1] = '|'
                    results.extend(process_beams(new_lines, j + 1))
                # Option 2: turn i+1 to '|'
                if i < len(line) - 1 and lines[j + 1][i + 1] == '.':
                    new_lines = copy.deepcopy(lines)
                    new_lines[j + 1][i + 1] = '|'
                    results.extend(process_beams(new_lines, j + 1))
        elif line[i] == '|':
            if lines[j + 1][i] == '.':
                new_lines = copy.deepcopy(lines)
                new_lines[j + 1][i] = '|'
                results.extend(process_beams(new_lines, j + 1))
    if not results:
        # No splits, just continue to next line
        results.extend(process_beams(lines, j + 1))
    return results

def main(filename):
    lines = []
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            lines.append(list(line))

    all_combinations = process_beams(lines)
    print(f"Total combinations: {len(all_combinations)}")
    # for idx, combo in enumerate(all_combinations):
    #     print(f"Combination {idx+1}:")
    #     for l in combo:
    #         print(''.join(l))
    #     print()

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day7_2.py <filename>")
    else:
        main(sys.argv[1])
