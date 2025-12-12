import time
import re

def rotate_shape(shape):
    # Rotates the shape 90 degrees clockwise
    return [''.join(row[i] for row in reversed(shape)) for i in range(len(shape[0]))]

def get_all_rotations(shape):
    rotations = []
    current = shape
    for _ in range(4):
        if current not in rotations:
            rotations.append(current)
        current = rotate_shape(current)
    return rotations

def can_place(layout, shape, row, col):
    for r, line in enumerate(shape):
        for c, ch in enumerate(line):
            if ch != '.':
                if row + r >= len(layout) or col + c >= len(layout[0]) or layout[row + r][col + c] != '.':
                    return False
    return True

def place_shape(layout, shape, row, col, mark):
    for r, line in enumerate(shape):
        for c, ch in enumerate(line):
            if ch != '.':
                layout[row + r][col + c] = mark

def remove_shape(layout, shape, row, col):
    for r, line in enumerate(shape):
        for c, ch in enumerate(line):
            if ch != '.':
                layout[row + r][col + c] = '.'

def backtrack(layout, shapes, counts, marks, idx=0):
    if idx == len(shapes):
        return True, layout
    if counts[idx] == 0:
        return backtrack(layout, shapes, counts, marks, idx + 1)
    for rotation in get_all_rotations(shapes[idx]):
        for r in range(len(layout) - len(rotation) + 1):
            for c in range(len(layout[0]) - len(rotation[0]) + 1):
                if can_place(layout, rotation, r, c):
                    place_shape(layout, rotation, r, c, marks[idx])
                    counts[idx] -= 1
                    success, result = backtrack(layout, shapes, counts, marks, idx)
                    if success:
                        return True, result
                    counts[idx] += 1
                    remove_shape(layout, rotation, r, c)
    return False, layout

def read_shapes_and_regions(filename):
    shapes = []
    regions = []
    with open(filename, 'r') as f:
        shape = []
        for line in f:
            if ':' in line:
                match_shape = re.match(r'^(\d+):', line.strip())
                match_region = re.match(r'^(\d+)x(\d+):\s*((?:\d+\s*)+)$', line.strip())
                if match_shape:
                    if shape:
                        shapes.append(shape)
                        shape = []
                elif match_region:
                    if shape:
                        shapes.append(shape)
                        shape = []
                    rows = int(match_region.group(1))
                    cols = int(match_region.group(2))
                    numbers = [int(n) for n in match_region.group(3).split()]
                    regions.append((rows, cols, numbers))
            elif line.strip() == '':
                if shape:
                    shapes.append(shape)
                    shape = []
            else:
                shape.append(line.strip())
        if shape:
            shapes.append(shape)
    return shapes, regions

def shape_area(shape):
    return sum(line.count('#') for line in shape)

def main(filename):
    start_time = time.time()
    total_regions = 0
    shapes, regions = read_shapes_and_regions(filename)

    for region_idx, (rows, cols, numbers) in enumerate(regions):
        region_area = rows * cols
        shapes_to_fit = [shapes[i] for i, count in enumerate(numbers) if count > 0]
        counts_to_fit = [numbers[i] for i, count in enumerate(numbers) if count > 0]
        marks = [chr(65 + i) for i, count in enumerate(numbers) if count > 0]
        total_shape_area = sum(shape_area(shape) * count for shape, count in zip(shapes_to_fit, counts_to_fit))
        if total_shape_area > region_area:
            print(f'Discarding region {region_idx} as impossible to fill.')
            continue  # Skip impossible region
        region_layout = [['.' for _ in range(cols)] for _ in range(rows)]
        success, filled_layout = backtrack(region_layout, shapes_to_fit, counts_to_fit, marks)
        if success:
            total_regions += 1
            print(f"Region {region_idx} filled layout:")
            for line in filled_layout:
                print(''.join(line))
            print()
    end_time = time.time()
    print("Total Regions:", total_regions)
    print("Time spent: {:.6f} seconds".format(end_time - start_time))

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day12_1.py <filename>")
    else:
        main(sys.argv[1])
