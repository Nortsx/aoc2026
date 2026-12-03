with (open("input.txt", "r") as f):
    forest_map = []
    lines = f.readlines()
    squares = 0
    for line in lines:
        forest_map.append(list(line.strip()))

    for i in range(len(forest_map)):
        for j in range(len(forest_map[i])):
            if forest_map[j][i] == "#":
                #left corner, check others
                distance = 1
                while True:
                    if i + distance >= len(forest_map) or j + distance >= len(forest_map[i]):
                        break
                    corners = [(j + distance, i),
                               (j, i + distance),
                               (j + distance, i + distance),]
                    if all(forest_map[x][y] == "#" for x,y in corners):
                        squares += 1
                    distance += 1
    print(squares)