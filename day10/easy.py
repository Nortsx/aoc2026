from collections import deque

directions = [
    (0, -1),
    (0, 1),
    (-1, 0),
    (1, 0),
]

def find_shortest_path(start, end, grid):
    seen = {start}
    to_go = deque([[start]])
    while to_go:
        current_path = to_go.popleft()
        for direction in directions:
            next_coord = (current_path[-1][0] + direction[0], current_path[-1][1] + direction[1])
            if next_coord == end:
                return current_path
            if grid[next_coord[1]][next_coord[0]] != "#" and next_coord not in seen:
                seen.add(next_coord)
                to_go.append(current_path + [next_coord])
    return None

with open('input.txt', 'r') as f:
    fields = []
    new_field = []
    idx = 0
    for line in f.readlines():
        if line == '\n':
            fields.append(new_field)
            new_field = []
        else:
            new_field.append(list(line.strip()))
    fields.append(new_field)

total_product = 1
for field in fields:
    #find all robots
    #shortest path for each
    robots_positions = []
    end_positions = []
    for y in range(len(field)):
        for x in range(len(field[y])):
            if field[y][x] == '@':
                robots_positions.append((x, y))
            if field[y][x] == 'S':
                end_positions.append((x, y))
    total_instructions_length = 0
    for idx in range(len(robots_positions)):
        robot_position = robots_positions[idx]
        end_position = end_positions[idx]
        path = find_shortest_path(robot_position, end_position, field)
        total_instructions_length += len(path)

    total_product *= total_instructions_length

print(total_product)

    # for robot in robots_positions:
    #
    # print(robots_positions)
    # print(end_positions)

