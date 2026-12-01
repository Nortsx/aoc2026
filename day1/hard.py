

with open("input.txt", "r") as f:
    lines = f.readlines()
    ids = map(int, lines)
    count = {}
    for id in ids:
        count[id] = count.get(id, 0) + 1

    vals = []
    for i in range(3):
        current_min = int(1e9)
        current_min_key = 0
        for key, value in count.items():
            if value < current_min:
                current_min = value
                current_min_key = key

        vals.append(current_min_key)
        del count[current_min_key]

print(vals[0] * vals[1] * vals[2])
