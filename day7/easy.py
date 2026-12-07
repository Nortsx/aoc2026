from collections import defaultdict

instructions = defaultdict(tuple)

with open("input.txt", "r") as f:
    lines = f.readlines()
    for line in lines:
        arg_line = line.strip()
        if arg_line.find("is at") != -1:
            instr_split = arg_line.split(" is at ")
            instructions[instr_split[0].strip()] = ("=", [int(x) for x in instr_split[1].split(",")])
        elif arg_line.find("is between") != -1:
            instr_split = arg_line.split(" is between ")
            instructions[instr_split[0].strip()] = ("||", instr_split[1].split(" and "))
        elif arg_line.find("is") != -1:
            instr_split = arg_line.split("is")
            args_split = instr_split[1].split(" from ")
            instructions[instr_split[0].strip()] = ("->",[int(x) for x in args_split[0].split(",")] ,args_split[1])


def find_coords(label):
    if instructions[label][0] == "=":
        return instructions[label][1]
    elif instructions[label][0] == "||":
        first_coord = find_coords(instructions[label][1][0])
        second_coord = find_coords(instructions[label][1][1])
        return (first_coord[0] + second_coord[0]) / 2, (first_coord[1] + second_coord[1]) / 2
    elif instructions[label][0] == "->":
        origin_coord = find_coords(instructions[label][2])
        return origin_coord[0] + instructions[label][1][0], origin_coord[1] + instructions[label][1][1]
    return None


print(find_coords("SHOVEL"))
