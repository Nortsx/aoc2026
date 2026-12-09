
from day9.util import find_connection, figurines, print_grid, calc_time_for_grid, \
    trace_connection

turn_flip = {
    "L":"R",
    "R":"L",
    "U":"D",
    "D":"U",
}

possible_turns = {value: key for key, value in figurines.items()}
possible_turns["."] = "LURD"

with open("input.txt", "r") as f:
    motherboard_grid =  [list(line.strip()) for line in f.readlines()]

filled_flag = True


#no points left
while filled_flag:
    filled_flag = False
    for y in range(len(motherboard_grid)):
        for x in range(len(motherboard_grid[y])):
            figurine = find_connection(x, y, motherboard_grid)
            if figurine:
                motherboard_grid[y][x] = figurine
                filled_flag = True
            else:
                trace_figurine = trace_connection(x, y, motherboard_grid)
                if trace_figurine:
                    motherboard_grid[y][x] = trace_figurine
                    filled_flag = True


print_grid(motherboard_grid)

print(calc_time_for_grid(motherboard_grid))