def main(filename):
    # First we read the ID ranges of fresh ingredients
    # Then, after an empty line we read the IDs and those that aren't included in any range are spoiled
    lines = []
    total_result = 0
    operators_line = ''

    with (open(filename, 'r') as f):
        for line in f:
            print(f"Processing line: {line}")

            if line[0] == '*' or line[0] == '+' or line[0] == '-' or line[0] == '/':
                operators_line = line
            else:
                lines.append(line)

        max_line_length = len(operators_line)
        max_num_lines = len(lines)

        i = 0
        previous_operator_index = -1
        while i < max_line_length:
            # num_digits = 0
            num_operators_found = 0
            while num_operators_found < 2:
                # if operators_line[i] == ' ':
                #     num_digits += 1
                if operators_line[i] in ['*', '+', '-', '/']:
                    num_operators_found += 1
                    if num_operators_found == 1:
                        previous_operator_index = i
                        operator = operators_line[i]

                if num_operators_found <= 1:
                    i += 1
                elif num_operators_found == 2:
                    i -= 1
                    print(f"Breaking at position {i}")

            num_digits = i - previous_operator_index
            print(f"Found operator '{operator}' at position {previous_operator_index}")
            print(f"Number of digits before this operator: {num_digits}")

            current_total = 0


            for k in reversed(range(num_digits)):
                num_str = ''
                for j in range(max_num_lines):
                     num_str += str(lines[j][previous_operator_index+k]) if lines[j][previous_operator_index+k].isdigit() else ''

                print(f"Extracted number string: {num_str}")
                if current_total == 0:
                    current_total = int(num_str)
                else:
                    if operator == '*':
                        current_total *= int(num_str)
                    elif operator == '+':
                        current_total += int(num_str)
                    elif operator == '-':
                        current_total -= int(num_str)
                    elif operator == '/':
                        current_total /= int(num_str)
            print(f"Current total after processing digits: {current_total}")
            total_result += current_total

    print(f"Total sum: {total_result}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day6_2.py <filename>")
    else:
        main(sys.argv[1])