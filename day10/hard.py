import heapq
import itertools
from collections import deque
from math import inf

directions = {(0, -1): "U", (0, 1): "D", (-1, 0): "L", (1, 0): "R"}

def move(coord, direction, grid):
    nx, ny = coord[0] + direction[0], coord[1] + direction[1]
    if grid[ny][nx] == "#":
        return coord          # blocked: robot stays where it is
    return (nx, ny)

def reachable_cells(start, grid):
    seen = {start}
    queue = deque([start])
    while queue:
        cell = queue.popleft()
        for direction in directions:
            nxt = move(cell, direction, grid)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen

def build_pair_table(cells_a, cells_b, grid):
    came_from = {}
    for a, b in itertools.product(cells_a, cells_b):
        for direction in directions:
            nxt = (move(a, direction, grid), move(b, direction, grid))
            came_from.setdefault(nxt, []).append((a, b))

    # S get distance 0
    dist = {}
    queue = deque()
    for a, b in itertools.product(cells_a, cells_b):
        if grid[a[1]][a[0]] == "S" and grid[b[1]][b[0]] == "S":
            dist[(a, b)] = 0
            queue.append((a, b))

    # 3c: backward BFS
    while queue:
        state = queue.popleft()
        for prev in came_from.get(state, []):
            if prev not in dist:
                dist[prev] = dist[state] + 1
                queue.append(prev)
    return dist

def find_shortest_simultaneous_path(start, grid):
    # build one table per pair of robots
    cells = [reachable_cells(robot, grid) for robot in start]
    tables = {}
    for i, j in itertools.combinations(range(len(start)), 2):
        tables[(i, j)] = build_pair_table(cells[i], cells[j], grid)

    # h = the worst pair
    def h(state):
        best = 0
        for (i, j), table in tables.items():
            d = table.get((state[i], state[j]))
            if d is None:
                return None
            best = max(best, d)
        return best

    best_g = {start: 0}
    heap = [(h(start), 0, start, "")]     # (f, g, state, path)
    while heap:
        f, g, state, path = heapq.heappop(heap)
        if g > best_g[state]:
            continue                      # outdated entry, a shorter route was found later
        if all(grid[y][x] == "S" for x, y in state):
            return path
        for direction, letter in directions.items():
            nxt = tuple(move(c, direction, grid) for c in state)
            new_g = g + 1
            if new_g < best_g.get(nxt, inf):
                h_next = h(nxt)
                if h_next is None:
                    continue              # dead end
                best_g[nxt] = new_g
                heapq.heappush(heap, (new_g + h_next, new_g, nxt, path + letter))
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
    total_instructions_length = 0

    starts = tuple(robots_positions)
    cells_one = reachable_cells(starts[0], field)
    cells_two = reachable_cells(starts[1], field)
    path = find_shortest_simultaneous_path(starts, field)
    total_product *= len(path)

print(total_product)
