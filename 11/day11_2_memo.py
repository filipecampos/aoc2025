import time


def count_paths(outputs, current, visited_dac, visited_fft, memo):
    key = (current, visited_dac, visited_fft)
    if key in memo:
        return memo[key]
    if current == "out":
        return int(visited_dac and visited_fft)
    visited_dac = visited_dac or (current == "dac")
    visited_fft = visited_fft or (current == "fft")
    total = 0
    for next_machine in outputs.get(current, []):
        total += count_paths(outputs, next_machine, visited_dac, visited_fft, memo)
    memo[key] = total
    return total

def main(filename):
    start_time = time.time()
    outputs = {}
    with open(filename, 'r') as f:
        for line in f:
            if ':' in line:
                key, vals = line.strip().split(':', 1)
                outputs[key.strip()] = [x.strip() for x in vals.split() if x and len(x) == 3]
    memo = {}
    total_paths = count_paths(outputs, "svr", False, False, memo)
    end_time = time.time()
    print(outputs)
    print("Total Machines:", len(outputs))
    print("Total Paths (visiting dac and fft):", total_paths)
    print("Time spent: {:.6f} seconds".format(end_time - start_time))

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day11_2_memo.py <filename>")
    else:
        main(sys.argv[1])