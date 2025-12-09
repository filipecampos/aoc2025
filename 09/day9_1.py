def main(filename):
    points = []
    largest_area = 0

    with open(filename, 'r') as f:
        for line in f:
            x, y = [int(x) for x in line.strip().split(',')]
            points.append((x, y))

    for i, (x1, y1) in enumerate(points):
        for j, (x2, y2) in enumerate(points):
            if i == j:
                continue
            area = (1 + abs(x1 - x2)) * (1 + abs(y1 - y2))
            if area > largest_area:
                largest_area = area

    print("largest area:", largest_area)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day9_1.py <filename>")
    else:
        main(sys.argv[1])
