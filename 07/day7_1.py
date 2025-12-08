def main(filename):
    lines = []
    total_num_splits = 0

    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            lines.append(list(line))

        for j in range(len(lines)):
            line = lines[j]
            print("Processing line:", line)

            for i in range(len(line)):
                if line[i] == 'S':
                    print("Starting beam at position:", i)
                    if j < len(lines) - 1 and lines[j + 1][i] == '.':
                        lines[j + 1][i] = '|'
                elif line[i] == '^':
                    if j > 0 and lines[j - 1][i] == '|':
                        print("Splitting beam at position:", i)
                        total_num_splits += 1
                        if j < len(lines) - 1:
                            if i > 0 and lines[j + 1][i-1] == '.':
                                lines[j + 1][i-1] = '|'
                            if i < len(line) -1 and lines[j + 1][i+1] == '.':
                                lines[j + 1][i+1] = '|'
                elif line[i] == '|':
                    if j < (len(lines) - 1) and lines[j + 1][i] == '.':
                        lines[j + 1][i] = '|'

    print(f"Total num splits: {total_num_splits}")
    print("Final state of lines:")
    for line in lines:
        print(line)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day7_1.py <filename>")
    else:
        main(sys.argv[1])
