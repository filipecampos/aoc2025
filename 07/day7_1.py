def main(filename):
    lines = []
    total_num_splits = 0
    operators_line = ''
    beams = []

    with open(filename, 'r') as f:
        for line in f:
            new_beams = []
            line = line.strip()
            print("Processing line:", line)

            for i in range(len(line)):
                if line[i] == 'S':
                    new_beams.append(i)
                    print("Starting beam at position:", i)
                elif line[i] == '^':
                    if i in beams:
                        print("Splitting beam at position:", i)
                        total_num_splits += 1
                        beams.remove(i)
                        if i > 0:
                            new_beams.append(i-1)
                        if i < len(line) - 1:
                            new_beams.append(i+1)

            for beam in beams:
                new_beams.append(beam)
            lines.append(line)
            beams = new_beams
            print("Current beams at positions:", beams)

    print(f"Total num splits: {total_num_splits}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day7_1.py <filename>")
    else:
        main(sys.argv[1])
