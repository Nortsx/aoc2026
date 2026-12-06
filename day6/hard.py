from collections import defaultdict
connections = defaultdict(set)
with (open("input.txt", "r") as f):
    lines = f.readlines()
    for line in lines:
        first_node = line.split("-")[0]
        attached_nodes = line.split("-")[1].strip().split(",")
        for node in attached_nodes:
            connections[first_node].add(node)
            connections[node].add(first_node)

    print(connections["1"])
    print(connections["2"])
    print(connections["3"])

    corners = []
    for node in connections:
        if len(connections[node]) == 2:
            corners.append(node)

    # take a corner and build a vis
