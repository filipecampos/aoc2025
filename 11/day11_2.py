import time


def main(filename):
    start_time = time.time()
    total_paths = 0  # every path between you and out
    outputs = {}
    with open(filename, 'r') as f:
        for line in f:
            if ':' in line:
                key, vals = line.strip().split(':', 1)
                outputs[key.strip()] = [x.strip() for x in vals.split() if x and len(x) == 3]

    # We start with one machine "you" and explore all possible paths to "out"
    to_explore = [("you", 1)]  # (machine, path_count)
    while to_explore:
        current_machine, path_count = to_explore.pop()
        if current_machine == "out":
            total_paths += path_count
            continue
        if current_machine in outputs:
            for next_machine in outputs[current_machine]:
                to_explore.append((next_machine, path_count))

    end_time = time.time()
    print(outputs)
    print("Total Machines:", len(outputs))
    print("Total Paths:", total_paths)
    print("Time spent: {:.6f} seconds".format(end_time - start_time))

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day11_1.py <filename>")
    else:
        main(sys.argv[1])