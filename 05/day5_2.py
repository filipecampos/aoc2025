def merge_ranges_incremental(ranges_list):
    """Merge overlapping ranges incrementally - optimized for when ranges are added one at a time"""
    if not ranges_list:
        return []

    if len(ranges_list) == 1:
        return ranges_list

    merged = []
    for current_start, current_end in ranges_list:
        # Check if this range can be merged with any existing range
        merged_with_existing = False
        for i, (existing_start, existing_end) in enumerate(merged):
            # Check if ranges overlap or are adjacent
            if (current_start <= existing_end + 1 and current_end >= existing_start - 1):
                # Merge the ranges
                new_start = min(current_start, existing_start)
                new_end = max(current_end, existing_end)
                merged[i] = (new_start, new_end)
                print(f"Merged range ({current_start}, {current_end}) with existing ({existing_start}, {existing_end}) -> ({new_start}, {new_end})")
                merged_with_existing = True
                break

        if not merged_with_existing:
            merged.append((current_start, current_end))

    # After merging, we might need another pass to merge newly created overlapping ranges
    if len(merged) > 1:
        merged.sort(key=lambda x: x[0])
        final_merged = [merged[0]]
        for current_start, current_end in merged[1:]:
            last_start, last_end = final_merged[-1]
            if current_start <= last_end + 1:
                final_merged[-1] = (last_start, max(last_end, current_end))
            else:
                final_merged.append((current_start, current_end))
        return final_merged

    return merged

def main(filename):
    # Read ranges and merge them incrementally as we read each line
    merged_ranges = []

    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            print(f"Processing line: '{line}'")

            if line == "":
                print("Finished reading ingredient ID ranges.")
                break
            else:
                start, end = map(int, line.split('-'))
                print(f"Processing range {start}-{end}")

                # Add the new range to our merged list
                new_range = (start, end)
                merged_ranges.append(new_range)

                # Sort and merge immediately
                merged_ranges.sort(key=lambda x: x[0])
                merged_ranges = merge_ranges_incremental(merged_ranges)

                print(f"Current merged ranges: {merged_ranges}")

    print(f"Final merged ranges: {merged_ranges}")

    # Calculate total coverage
    total_coverage = sum(end - start + 1 for start, end in merged_ranges)
    print(f"Total fresh ingredients: {total_coverage}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day5_2.py <filename>")
    else:
        main(sys.argv[1])
