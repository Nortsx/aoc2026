

with open("input.txt", "r") as f:
    lines = f.readlines()
    ids = map(int, lines)
    count = {}
    for id in ids:
        count[id] = count.get(id, 0) + 1

    vals = []
    for i in range(3):
        current_max = 0
        current_max_key = 0
        for key, value in count.items():
            if value > current_max:
                current_max = value
                current_max_key = key

        vals.append(current_max_key)
        del count[current_max_key]
    print(vals)

print(vals[0] * vals[1] * vals[2])
