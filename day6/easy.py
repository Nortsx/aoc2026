from collections import defaultdict
from collections import deque

def find_shortest_path(start, end, connections):
    seen = {start}
    to_go = deque([(start, 0)])
    while to_go:
        node, dist = to_go.popleft()
        for nxt in connections[node]:
            if nxt == end:
                return dist + 1
            if nxt not in seen:
                seen.add(nxt)
                to_go.append((nxt, dist + 1))
    return None

connections = defaultdict(set)
with (open("input.txt", "r") as f):
    lines = f.readlines()
    for line in lines:
        first_node = line.split("-")[0]
        attached_nodes = line.split("-")[1].strip().split(",")
        for node in attached_nodes:
            connections[first_node].add(node)
            connections[node].add(first_node)


    corners = []
    for node in connections:
        if len(connections[node]) == 2:
            corners.append(node)

    for node in connections:
        if node not in corners:
            distances = set()
            for corner_node in corners:
                distances.add(find_shortest_path(node, corner_node, connections))
            if len(distances) == 1:
                print(node)
                break
