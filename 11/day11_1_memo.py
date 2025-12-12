import time


def count_paths(outputs, current, memo):
    if current == "out":
        return 1
    if current in memo:
        return memo[current]
    total = 0
    for next_machine in outputs.get(current, []):
        total += count_paths(outputs, next_machine, memo)
    memo[current] = total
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
    total_paths = count_paths(outputs, "you", memo)

    end_time = time.time()
    print(outputs)
    print("Total Machines:", len(outputs))
    print("Total Paths:", total_paths)
    print("Time spent: {:.6f} seconds".format(end_time - start_time))

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day11_1_memo.py <filename>")
    else:
        main(sys.argv[1])