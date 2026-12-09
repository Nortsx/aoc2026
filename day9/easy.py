from day9.util import print_grid, calc_time_for_grid, find_connection

# checks are going L U R D

with open("input.txt", "r") as f:
    motherboard_grid =  [list(line.strip()) for line in f.readlines()]

filled_flag = True

#go over the grid multiple times

while filled_flag:
    filled_flag = False
    for y in range(len(motherboard_grid)):
        for x in range(len(motherboard_grid[y])):
            figurine = find_connection(x, y, motherboard_grid)
            if figurine:
                motherboard_grid[y][x] = figurine
                filled_flag = True


print(calc_time_for_grid(motherboard_grid))
print_grid(motherboard_grid)