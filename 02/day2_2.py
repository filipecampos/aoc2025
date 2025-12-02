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
                    num_chars = len(id_string)
                    # get divisors of num_chars
                    divisors = [i for i in range(1, num_chars) if num_chars % i == 0]

                    # For each divisor check if all the segments are equal
                    for d in divisors:
                        segments = [id_string[i:i + d] for i in range(0, num_chars, d)]
                        first_segment = segments[0]
                        all_equal = True
                        for segment in segments:
                            # print(f"ID: {id}, Segment size: {d}, Segment: {segment} Segments: {segments}")
                            all_equal = all_equal and (first_segment == segment)

                        if all_equal:
                            print(f"Invalid ID found (repeating segments): {id}")
                            invalid_ids_sum += id
                            break

    print(f"The sum of all invalid IDs is: {invalid_ids_sum}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day2_1.py <filename>")
    else:
        main(sys.argv[1])