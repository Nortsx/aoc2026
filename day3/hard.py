def check_diagonal_square(forest_map, i, j):
    local_squares = 0
    for delta_a in range(1, len(forest_map[i]) - j):
        for delta_b in range(0, j + 1):
            if i + delta_a + delta_b >= len(forest_map[i]):
                break
            corners = [(j + delta_a, i + delta_b),
                       (j + delta_a - delta_b, i + delta_b + delta_a),
                       (j - delta_b, i + delta_a)]
            if all(forest_map[y][x] == "#" for x, y in corners):
                local_squares += 1

    return local_squares

with (open("input.txt", "r") as f):
    forest_map = []
    lines = f.readlines()
    squares = 0
    for line in lines:
        forest_map.append(list(line.strip()))

    for i in range(len(forest_map)):
        for j in range(len(forest_map[i])):
            if forest_map[i][j] == "#":
                squares += check_diagonal_square(forest_map, i, j)

    print(squares)