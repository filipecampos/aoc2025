import time

def main(filename):
    start_time = time.time()
    total_paths = 0
    outputs = {}
    with open(filename, 'r') as f:
        for line in f:
            if ':' in line:
                key, vals = line.strip().split(':', 1)
                outputs[key.strip()] = [x.strip() for x in vals.split() if x and len(x) == 3]

    to_explore = [("svr", [])]  # (machine, path_so_far)
    while to_explore:
        current_machine, path_so_far = to_explore.pop()
        new_path = path_so_far + [current_machine]
        if current_machine == "out":
            if "fft" in new_path and "dac" in new_path:
                total_paths += 1
            continue
        for next_machine in outputs.get(current_machine, []):
            to_explore.append((next_machine, new_path))

    end_time = time.time()
    print(outputs)
    print("Total Machines:", len(outputs))
    print("Total Paths:", total_paths)
    print("Time spent: {:.6f} seconds".format(end_time - start_time))

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day11_2.py <filename>")
    else:
        main(sys.argv[1])
