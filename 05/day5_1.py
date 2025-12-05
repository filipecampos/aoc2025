def main(filename):
    # First we read the ID ranges of fresh ingredients
    # Then, after an empty line we read the IDs and those that aren't included in any range are spoiled
    ranges = []
    ranges_processed = False
    total_fresh_ingredients = 0

    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if line == "":
                ranges_processed = True
                print("Finished reading ingredient ID ranges.")
            elif not ranges_processed:
                start, end = map(int, line.split('-'))
                ranges.append((start, end))
                print(f"Added ingredient ID range: {start}-{end}")
            else:
                print(f"Added ingredient ID: {line}")
                ingredient_id = int(line)
                is_fresh = any(start <= ingredient_id <= end for start, end in ranges)
                if is_fresh:
                    total_fresh_ingredients += 1
                    print(f"Ingredient ID {ingredient_id} is fresh.")
                else:
                    print(f"Ingredient ID {ingredient_id} is spoiled.")
    print(f"Total fresh ingredients: {total_fresh_ingredients}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day5_1.py <filename>")
    else:
        main(sys.argv[1])