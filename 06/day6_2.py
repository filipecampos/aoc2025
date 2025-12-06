def main(filename):
    lines = []
    total_result = 0
    operators_line = ''

    with open(filename, 'r') as f:
        for line in f:
            if line[0] in ['*', '+', '-', '/']:
                operators_line = line.rstrip('\n')
            else:
                lines.append(line.rstrip('\n'))

        max_line_length = len(operators_line)
        max_num_lines = len(lines)

        i = 0
        previous_operator_index = -1
        while i < max_line_length:
            num_operators_found = 0
            while num_operators_found < 2 and i < max_line_length:
                if operators_line[i] in ['*', '+', '-', '/']:
                    num_operators_found += 1
                    if num_operators_found == 1:
                        previous_operator_index = i
                        operator = operators_line[i]
                if num_operators_found <= 1:
                    i += 1
                elif num_operators_found == 2:
                    i -= 1

            num_digits = i - previous_operator_index
            current_total = 0
            for k in reversed(range(num_digits)):
                num_str = ''
                for j in range(max_num_lines):
                    ch = lines[j][previous_operator_index + k]
                    num_str += ch if ch.isdigit() else ''
                if num_str:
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
            total_result += current_total
            i += 1

        # Handle the last operator and digits if not processed
        if previous_operator_index + 1 < max_line_length:
            num_digits = max_line_length - previous_operator_index - 1
            current_total = 0
            for k in reversed(range(num_digits)):
                num_str = ''
                for j in range(max_num_lines):
                    ch = lines[j][previous_operator_index + 1 + k]
                    num_str += ch if ch.isdigit() else ''
                if num_str:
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
            total_result += current_total

    print(f"Total sum: {total_result}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day6_2.py <filename>")
    else:
        main(sys.argv[1])
