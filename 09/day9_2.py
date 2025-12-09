def is_point_on_segment(p, a, b):
    # Check if point p is on segment ab
    (x, y), (x1, y1), (x2, y2) = p, a, b
    if min(x1, x2) <= x <= max(x1, x2) and min(y1, y2) <= y <= max(y1, y2):
        # Collinear check
        return (x2 - x1) * (y - y1) == (y2 - y1) * (x - x1)
    return False

def is_point_in_polygon(point, polygon):
    # Edge check
    for i in range(len(polygon)):
        a = polygon[i]
        b = polygon[(i + 1) % len(polygon)]
        if is_point_on_segment(point, a, b):
            return True
    # Ray casting
    x, y = point
    n = len(polygon)
    inside = False
    for i in range(n):
        xi, yi = polygon[i]
        xj, yj = polygon[(i + 1) % n]
        if ((yi > y) != (yj > y)):
            x_intersect = (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi
            if x < x_intersect:
                inside = not inside
    return inside

def rectangle_corners(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return [
        (x1, y1),
        (x1, y2),
        (x2, y1),
        (x2, y2)
    ]

def get_polygon_edges(points):
    n = len(points)
    edges = []
    for i in range(n):
        a = points[i]
        b = points[(i + 1) % n]  # Wrap around to form closed polygon
        edges.append((a, b))
    return edges

def main(filename):
    points = []
    with open(filename, 'r') as f:
        for line in f:
            x, y = [int(x) for x in line.strip().split(',')]
            points.append((x, y))

    n = len(points)
    if n < 3:
        print("Need at least 3 points to form a closed figure.")
        return

    # Example usage in your main function:
    edges = get_polygon_edges(points)
    print(len(edges), "edges found in the polygon.")

    largest_area = 0
    for i in range(n):
        for j in range(i + 1, n):
            corners = rectangle_corners(points[i], points[j])
            # print("Checking rectangle with corners:", corners)
            if all(is_point_in_polygon(c, points) for c in corners):
                area = (1 + abs(points[i][0] - points[j][0])) * (1 + abs(points[i][1] - points[j][1]))
                if area > largest_area:
                    largest_area = area
                    print("New largest rectangle found with area:", largest_area, "using points:", points[i], points[j])

    print("Largest rectangle area fully inside polygon:", largest_area)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python day9_2.py <filename>")
    else:
        main(sys.argv[1])
