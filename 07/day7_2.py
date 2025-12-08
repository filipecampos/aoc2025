def process_beams(lines, j=0):
    if j >= len(lines) - 1:
        return 1
    count = 0
    line = lines[j]
    for i in range(len(line)):
        if line[i] == 'S':
            if lines[j + 1][i] == '.':
                new_lines = [row[:] for row in lines]
                new_lines[j + 1][i] = '|'
                count += process_beams(new_lines, j + 1)
        elif line[i] == '^':
            if j > 0 and lines[j - 1][i] == '|':
                if i > 0 and lines[j + 1][i - 1] == '.':
                    new_lines = [row[:] for row in lines]
                    new_lines[j + 1][i - 1] = '|'
                    count += process_beams(new_lines, j + 1)
                if i < len(line) - 1 and lines[j + 1][i + 1] == '.':
                    new_lines = [row[:] for row in lines]
                    new_lines[j + 1][i + 1] = '|'
                    count += process_beams(new_lines, j + 1)
        elif line[i] == '|':
            if lines[j + 1][i] == '.':
                new_lines = [row[:] for row in lines]
                new_lines[j + 1][i] = '|'
                count += process_beams(new_lines, j + 1)
    if count == 0:
        count += process_beams(lines, j + 1)
    return count

def main(filename):
    lines = []
    with open(filename, 'r') as f:
        for line in f:
            lines.append(list(line.strip()))

    tasks = []
    j = 0
    line = lines[j]
    for i in range(len(line)):
        if line[i] == 'S':
            if lines[j + 1][i] == '.':
                new_lines = [row[:] for row in lines]
                new_lines[j + 1][i] = '|'
                tasks.append((new_lines, j + 1))
        elif line[i] == '^':
            if j > 0 and lines[j - 1][i] == '|':
                if i > 0 and lines[j + 1][i - 1] == '.':
                    new_lines = [row[:] for row in lines]
                    new_lines[j + 1][i - 1] = '|'
                    tasks.append((new_lines, j + 1))
                if i < len(line) - 1 and lines[j + 1][i + 1] == '.':
                    new_lines = [row[:] for row in lines]
                    new_lines[j + 1][i + 1] = '|'
                    tasks.append((new_lines, j + 1))
        elif line[i] == '|':
            if lines[j + 1][i] == '.':
                new_lines = [row[:] for row in lines]
                new_lines[j + 1][i] = '|'
                tasks.append((new_lines, j + 1))
    if not tasks:
        total_combinations = process_beams(lines, j + 1)
    else:
        total_combinations = sum(process_beams(lines, j) for lines, j in tasks)

    print(f"Total combinations: {total_combinations}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day7_2.py <filename>")
    else:
        main(sys.argv[1])
