import string

def main(filename):
    total_output = 0
    with open(filename, 'r') as f:
        for line in f:
            stripped_line = line.strip()
            print(f"Processing battery bank: {stripped_line}")

            digits = [int(ch) for ch in stripped_line[:-1]]
            value1 = max(digits)
            idx1 = digits.index(value1)
            digits2 = [int(ch) for ch in stripped_line[idx1 + 1:]]
            value2 = max(digits2) if digits2 else 0

            final_value = (10 * value1) + value2
            print(f"Max values found: {value1}, {value2}. Final value: {final_value}")
            total_output += final_value
    print(f"Total output for all battery banks: {total_output}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day3_1.py <filename>")
    else:
        main(sys.argv[1])