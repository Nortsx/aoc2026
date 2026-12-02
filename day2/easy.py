pattern = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

with open("input.txt", "r") as f:
    commands = f.readline()

    current_pos = "r"
    total_distance = 0

    for char in commands:
        if pattern[char] > pattern[current_pos]:
            total_distance += pattern[char] - pattern[current_pos]
        else:
            total_distance += pattern[char] + 6 - pattern[current_pos]
        current_pos = char


    print(total_distance)