from collections import deque, defaultdict


def build_shortest_path(start, end, connections):
    seen = {start}
    to_go = deque([[start]])
    while to_go:
        path = to_go.popleft()
        for nxt in connections[path[-1]]:
            if nxt == end:
                return path + [end]
            if nxt not in seen:
                seen.add(nxt)
                to_go.append((path+ [nxt]))
    return None

def find_adjacent_corners(start_corner, corners, connections):
    distances = defaultdict(list)
    min_distance = float("inf")
    for corner in corners:
        if start_corner != corner:
            distance = len(build_shortest_path(start_corner, corner, connections)) - 1
            if distance < min_distance:
                min_distance = distance
            distances[distance].append(corner)
    return distances[min_distance]


#top, right, bottom, left
def build_lines(tleft_corner, tright_corner, bright_corner, bleft_corner, connections):
    top_elements = build_shortest_path(tleft_corner, tright_corner, connections)
    right_elements = build_shortest_path(tright_corner, bright_corner, connections)
    bottom_elements = build_shortest_path(bright_corner, bleft_corner, connections)
    left_elements = build_shortest_path(bleft_corner, tleft_corner, connections)

    return [top_elements, right_elements, bottom_elements, left_elements]


def build_field_from_given_corners(top_left_corner, top_right_corner, bottom_right_corner, bottom_left_corner, side_length, connections):
    offset = 0
    path_elements = set()
    field = [[0] * side_length for _ in range(side_length)]
    while True:
        grid_edges = build_lines(top_left_corner, top_right_corner, bottom_right_corner, bottom_left_corner,
                                 connections)
        path_elements.update(*grid_edges)
        new_corners = []
        top, right, bottom, left = grid_edges
        low, high = offset, side_length - offset - 1
        for i in range(high - low + 1):
            field[low][low + i] = top[i]
            field[low + i][high] = right[i]
            field[high][high - i] = bottom[i]
            field[high - i][low] = left[i]

        # tleft, tright, br, bl
        for determined_line in grid_edges:
            for neighbour in connections[determined_line[1]]:
                if neighbour not in path_elements:
                    new_corners.append(neighbour)

        if len(set(new_corners)) == 1:
            # found the middle
            field[side_length // 2][side_length // 2] = new_corners[0]
            return field

        offset += 1
        top_left_corner = new_corners[0]
        top_right_corner = new_corners[1]
        bottom_right_corner = new_corners[2]
        bottom_left_corner = new_corners[3]

def print_field(padding_length, side_length, file_name, field):
    resulting_string = ""
    for y in range(side_length):
        for x in range(side_length):
            resulting_string += f"{int(field[y][x]):0{padding_length}d}--"
        resulting_string = resulting_string[:-2]
        resulting_string += "\n"

    with open(file_name, "w") as f:
        f.write(resulting_string)

def find_in_field(element, field):
    for y in range(len(field)):
        for x in range(len(field[y])):
            if field[y][x] == element:
                return x, y
    return None