import concurrent.futures

def merge_ranges(ranges_list):
    """Merge overlapping ranges into a consolidated list"""
    if not ranges_list:
        return []

    # Sort ranges by start value
    ranges_list.sort(key=lambda x: x[0])
    merged = [ranges_list[0]]

    for current_start, current_end in ranges_list[1:]:
        last_start, last_end = merged[-1]

        # Check if current range overlaps with the last merged range
        if current_start <= last_end + 1:  # +1 to merge adjacent ranges
            # Merge the ranges
            merged[-1] = (last_start, max(last_end, current_end))
            print(f"Merged ranges ({last_start}, {last_end}) and ({current_start}, {current_end}) into ({merged[-1][0]}, {merged[-1][1]})")
        else:
            # No overlap, add as new range
            merged.append((current_start, current_end))

    return merged

def process_range(start_end_tuple):
    """Process a single range and return the range tuple (no longer returns a set)"""
    start, end = start_end_tuple
    print(f"Processing range {start}-{end} in thread")
    return (start, end)

def main(filename):
    # First we read the ID ranges of fresh ingredients
    # Then, after an empty line we read the IDs and those that aren't included in any range are spoiled
    ranges_list = []

    num_parallel = 20  # Number of threads to use

    # Read all ranges first
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            print(f"Processing line: '{line}'")

            if line == "":
                print("Finished reading ingredient ID ranges.")
                break
            else:
                start, end = map(int, line.split('-'))
                ranges_list.append((start, end))
                print(f"Added ingredient ID range: {start}-{end}")

    # Process ranges in parallel using ThreadPoolExecutor
    print(f"Processing {len(ranges_list)} ranges using threadpool with {num_parallel} workers...")
    processed_ranges = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=num_parallel) as executor:
        # Submit all range processing tasks
        future_to_range = {executor.submit(process_range, range_tuple): range_tuple for range_tuple in ranges_list}

        # Collect results as they complete
        for future in concurrent.futures.as_completed(future_to_range):
            range_tuple = future_to_range[future]
            try:
                processed_range = future.result()
                processed_ranges.append(processed_range)
                print(f"Completed processing range {range_tuple[0]}-{range_tuple[1]}")
            except Exception as exc:
                print(f"Range {range_tuple} generated an exception: {exc}")

    # Merge overlapping ranges
    print("Merging overlapping ranges...")
    merged_ranges = merge_ranges(processed_ranges)
    print(f"Final merged ranges: {merged_ranges}")

    # Calculate total coverage
    total_coverage = sum(end - start + 1 for start, end in merged_ranges)
    print(f"Total fresh ingredients: {total_coverage}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day5_2_threaded.py <filename>")
    else:
        main(sys.argv[1])