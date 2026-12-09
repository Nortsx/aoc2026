print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

directions = {
    "L": (-1,0),
    "U": (0,-1),
    "R": (1,0),
    "D": (0,1),
}

flipped_directions = {
    "L":"R",
    "U":"D",
    "R":"L",
    "D":"U",
}

figurines = {
    "LR": "-",
    "UD": "|",
    "RD": "F",
    "LD": "7",
    "UR": "L",
    "LU": "J"
}

flipped_figurines = {
    "-": "LR",
    "|": "UD",
    "F": "RD",
    "7": "LD",
    "L": "UR",
    "J": "LU"
}

acceptable_connections = {
    "L": [".","-","F","L"],
    "U": [".","|","F","7"],
    "R": [".","-","7","J"],
    "D": [".","|","L","J"],
}

acceptable_connections_figurines = {
    "L": ["-","F","L"],
    "U": ["|","F","7"],
    "R": ["-","7","J"],
    "D": ["|","L","J"],
}

turn_flip = {
    "L":"R",
    "R":"L",
    "U":"D",
    "D":"U",
}

def in_bounds(pos, grid):
    return 0 <= pos[1] < len(grid) and 0 <= pos[0] < len(grid[0])

def follow_the_path(pos, dir, grid):
    current_element = (pos, dir)
    while True:
        position, prev_direction = current_element
        if not in_bounds(position, grid):
            return None
        if grid[position[1]][position[0]] == ".":
            return position
        possible_directions = list(flipped_figurines[grid[position[1]][position[0]]])
        for direction in possible_directions:
            if direction != flipped_directions[prev_direction]:
                #calculate new position
                offset = directions[direction]
                current_element = ((position[0] + offset[0], position[1] + offset[1]), direction)


def trace_connection(pos_x, pos_y, grid):
    if grid[pos_y][pos_x] != ".":
        return None
    for direction in directions:
        pos_offset = directions[direction]
        neighbour_path_pos_in_grid = (pos_x + pos_offset[0], pos_y + pos_offset[1])
        if in_bounds(neighbour_path_pos_in_grid, grid):
            neighbour = grid[neighbour_path_pos_in_grid[1]][neighbour_path_pos_in_grid[0]]
            if neighbour in acceptable_connections_figurines[direction]:
                dot_end_of_path_position = follow_the_path(neighbour_path_pos_in_grid, direction, grid)
                if dot_end_of_path_position is None:
                    return None
                diff = (pos_x - dot_end_of_path_position[0], pos_y - dot_end_of_path_position[1])
                distance = abs(diff[0]) + abs(diff[1])
                if distance == 1:
                    directions_to_go = []
                    for second_direction in directions:
                        direction_offset = directions[second_direction]
                        potential_coordinate = (pos_x + direction_offset[0], pos_y + direction_offset[1])
                        if potential_coordinate not in [neighbour_path_pos_in_grid,dot_end_of_path_position] and in_bounds(potential_coordinate,grid):
                            if grid[potential_coordinate[1]][potential_coordinate[0]] in acceptable_connections[second_direction]:
                                directions_to_go.append(second_direction)
                    if len(directions_to_go) == 1:
                        for term in [direction + directions_to_go[0], directions_to_go[0] + direction]:
                            if term in figurines:
                                return figurines[term]
    return None

def find_connection(pos_x, pos_y, grid):
    #if . check connections if there are only two possibilities we know the figurine, tiles outside of MB, tiles containing no compatible figurines do not count, any . is adding uncertainty
    #check boundaries, so I can find corners
    can_connect = ""
    if grid[pos_y][pos_x] != ".":
        return None
    for direction in directions:
        pos_offset = directions[direction]
        if 0 <= pos_x + pos_offset[0] < len(grid[0]) and 0 <= pos_y + pos_offset[1] < len(grid):
            if grid[pos_y + pos_offset[1]][pos_x + pos_offset[0]] in acceptable_connections[direction]:
                can_connect += direction
    if len(can_connect) > 2:
        new_connection = ""
        for direction in can_connect:
            pos_offset = directions[direction]
            if grid[pos_y + pos_offset[1]][pos_x + pos_offset[0]] != ".":
                new_connection += direction
        can_connect = new_connection
    if len(can_connect) != 2:
        return None
    return figurines[can_connect]

def calc_time_for_grid(grid):
    time = 0

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != "." and grid[y][x] != "#":
                time += print_times[grid[y][x]] * (1 + y + x * 1000)

    return time

def print_grid(grid):
    with open("output.txt", "w") as f:
        for row in grid:
            f.write("".join(row) + "\n")