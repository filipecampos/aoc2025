def main(filename):
    with open(filename, 'r') as input_file:
        lines = input_file.readlines()
    line = lines[0].strip()
    worlds = [0] * len(line)
    # begin = len(line) // 2
    # Alternatively:
    begin = line.index('S')
    end = begin
    part1 = 0
    worlds[begin] = 1
    # Skip second row, then process every other row
    for row_idx in range(2, len(lines), 2):
        line = lines[row_idx].strip()
        begin -= 1
        end += 1
        for i in range(begin, end + 1):
            if worlds[i] and line[i] == '^':
                part1 += 1
                worlds[i - 1] += worlds[i]
                worlds[i + 1] += worlds[i]
                worlds[i] = 0
                i += 1  # next char cannot split (Python for-loop auto-increments)
    part2 = sum(worlds)
    print(f"part 1: {part1} part 2: {part2}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python reddit.py <filename>")
    else:
        main(sys.argv[1])