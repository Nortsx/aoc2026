import math
from collections import defaultdict

from day6.utils import find_adjacent_corners, build_field_from_given_corners, print_field, find_in_field

connections = defaultdict(set)
with open("input.txt") as f:
    for line in f:
        first_node, rest = line.strip().split("-")
        for node in rest.split(","):
            connections[first_node].add(node)
            connections[node].add(first_node)

corners = [node for node in connections if len(connections[node]) == 2]

side_length = int(math.sqrt(len(connections)))
padding_length = max(len(node) for node in connections)

desired_coords_id_one = (47,30)
desired_coords_id_two = (29,59)
desired_coords_id_three = (56,35)

find_id_coords = '2026'
#pick up a random corner,find other corners and build a frame

fields_options = []
for top_left_corner in corners:
    first, second = find_adjacent_corners(top_left_corner, corners, connections)
    #non flipped
    bottom_right_corner = next(c for c in corners if c != top_left_corner and c not in (first, second))

    for top_right_corner, bottom_left_corner in ((first, second), (second, first)):
        fields_options.append(build_field_from_given_corners(
            top_left_corner, top_right_corner, bottom_right_corner, bottom_left_corner,
            side_length, connections))

for field in fields_options:
    # print(field)
    one_pos = find_in_field('1', field)
    # print(one_pos)
    offset = (desired_coords_id_one[0] - one_pos[0], desired_coords_id_one[1] - one_pos[1])
    # print(offset)
    two_pos = find_in_field('2', field)
    if (offset[0] + two_pos[0], offset[1] + two_pos[1]) == desired_coords_id_two:
        three_pos = find_in_field('3', field)
        if (offset[0] + three_pos[0], offset[1] + three_pos[1]) == desired_coords_id_three:
            print("found it")
            #we found it
            target_pos = find_in_field(find_id_coords, field)
            print((offset[0] + target_pos[0], offset[1] + target_pos[1]))



