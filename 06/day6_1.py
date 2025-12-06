def main(filename):
    # First we read the ID ranges of fresh ingredients
    # Then, after an empty line we read the IDs and those that aren't included in any range are spoiled
    numbers = []
    operators = []
    total_result = 0

    with (open(filename, 'r') as f):
        for line in f:
            line = line.strip()
            print(f"Processing line: {line}")

            if line[0] == '*' or line[0] == '+' or line[0] == '-' or line[0] == '/':
                operators = line.split()
            else:
                numbers.append([int(e) for e in line.split() if e.lstrip('-').isdigit()])

        print(f"Numbers collected: {numbers}")
        print(f"Operators collected: {operators}")
        n = 0
        for op in operators:
            length = len(numbers)
            temp_result = numbers[0][n]
            print(f"Applying operator '{op}' starting on : {temp_result}")
            if op == '*':
                for i in range(1, length):
                    temp_result *= numbers[i][n]
            elif op == '+':
                for i in range(1, length):
                    temp_result += numbers[i][n]
            elif op == '-':
                for i in range(1, length):
                    temp_result -= numbers[i][n]
            elif op == '/':
                for i in range(1, length):
                    temp_result /= numbers[i][n]
            print(f"Result after applying '{op}': {temp_result}")
            total_result += temp_result
            n += 1

    print(f"Total sum: {total_result}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day6_1.py <filename>")
    else:
        main(sys.argv[1])