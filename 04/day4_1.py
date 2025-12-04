def main(filename):
    # The forklifts can only access a roll of paper
    # if there are fewer than four rolls of paper in the eight adjacent positions
    total_accessible_rolls = 0
    grid = []
    index = 0
    with open(filename, 'r') as f:
        for line in f:
            grid.append(list(line.strip()))
            print(f"Building grid of rolls of paper: {grid[index]}")
            index += 1

        print(f"Processing grid of rolls of paper...")
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == '@':
                    print(f"  Checking roll at position ({i}, {j})...")
                    adjacent_rolls = 0
                    for di in [-1, 0, 1]:
                        for dj in [-1, 0, 1]:
                            if di == 0 and dj == 0:
                                continue
                            ni, nj = i + di, j + dj
                            if 0 <= ni < len(grid) and 0 <= nj < len(grid[i]) and grid[ni][nj] == '@':
                                adjacent_rolls += 1

                    if adjacent_rolls < 4:
                        print(f"    Roll at ({i}, {j}) is accessible with {adjacent_rolls} adjacent rolls.")
                        total_accessible_rolls += 1

    print(f"Total accessible rolls: {total_accessible_rolls}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day4_1.py <filename>")
    else:
        main(sys.argv[1])