def main(filename):
    total_output = 0
    num_digits = 12
    with open(filename, 'r') as f:
        for line in f:
            stripped_line = line.strip()
            print(f"Processing battery bank: {stripped_line}")
            values = [-1 for _ in range(num_digits)]

            digits = [int(ch) for ch in stripped_line]
            previous_index = 0
            for i in range(num_digits):
                for j in range(previous_index, len(digits)-(num_digits-i)+1):
                    if digits[j] > values[i]:
                        values[i] = digits[j]
                        previous_index = j + 1

                # print(f"  Selected digit {i+1}: {values[i]} at index {previous_index-1}")

            # print(f"Max {num_digits}-digit values found (with gaps allowed): {values}")
            final_value = 0
            for i in range(num_digits):
                final_value += values[i] * (10 ** (num_digits - i - 1))
            print(f"Max value found! Final value: {final_value}")
            total_output += final_value
    print(f"Total output for all battery banks: {total_output}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day3_2.py <filename>")
    else:
        main(sys.argv[1])