import string

def main(filename):
    invalid_ids_sum = 0
    with open(filename, 'r') as f:
        for line in f:
            stripped_line = line.strip()
            ranges = stripped_line.split(',')
#            print(f"Processing ranges: {ranges}")
            for r in ranges:
                start, end = map(int, r.split('-'))
                print(f"Range from {start} to {end}")
                for id in range(start, end + 1):
                    id_string = str(id)
                    if len(id_string) % 2 == 0:  # Check if the ID has an even number of digits
                        mid_string = len(id_string) // 2
                        first_half = id_string[:mid_string]
                        second_half = id_string[mid_string:]
#                        print(f"ID: {id}, First half: {first_half}, Second half: {second_half}")
                        if first_half == second_half:
                            print(f"Invalid ID found: {id}")
                            invalid_ids_sum += id

    print(f"The sum of all invalid IDs is: {invalid_ids_sum}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day2_1.py <filename>")
    else:
        main(sys.argv[1])