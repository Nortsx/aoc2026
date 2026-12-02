pattern = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

# put inputs into a dict and try to find the same letter, if no, try to find the biggest next letter

def determine_distance(entry, prev_entry):
    if pattern[entry] > pattern[prev_entry]:
        return pattern[entry] - pattern[prev_entry]
    else:
        return pattern[entry] + 6 - pattern[prev_entry]

current_pos = "r"
total_distance = 0
with open("input.txt", "r") as f:
    commands = f.readline()

    leftover_cmds = {}
    for char in commands:
        leftover_cmds[char] = leftover_cmds.get(char, 0) + 1

    while len(leftover_cmds) > 0:
        if current_pos in leftover_cmds:
            total_distance += 6
            leftover_cmds[current_pos] = leftover_cmds.get(current_pos, 0) - 1
            if leftover_cmds.get(current_pos) == 0:
                del leftover_cmds[current_pos]
        else:
            #find max key and current pos diff in a pattern
            max_diff = 0
            next_key = ""
            for key in leftover_cmds.keys():
                diff = determine_distance(key, current_pos)
                if diff > max_diff:
                    max_diff = diff
                    next_key = key
            total_distance += max_diff
            leftover_cmds[next_key] = leftover_cmds.get(next_key, 0) - 1
            if leftover_cmds.get(next_key) == 0:
                del leftover_cmds[next_key]
            current_pos = next_key

    print(total_distance)
