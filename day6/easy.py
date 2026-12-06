from collections import defaultdict

from day6.utils import build_shortest_path

connections = defaultdict(set)
with open("input.txt") as f:
    for line in f:
        first_node, rest = line.strip().split("-")
        for node in rest.split(","):
            connections[first_node].add(node)
            connections[node].add(first_node)

    corners = [node for node in connections if len(connections[node]) == 2]

    for node in connections:
        if node not in corners:
            distances = set()
            for corner_node in corners:
                distances.add(len(build_shortest_path(node, corner_node, connections)))
            if len(distances) == 1:
                print(node)
                break
