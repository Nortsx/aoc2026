import math
import re


def find_step(position_find, alleged_step):
    next_step = alleged_step + 1
    length_before = len(seed) + (alleged_step*(alleged_step - 1)) // 2
    length_after = len(seed) + (next_step*(next_step - 1)) // 2
    if length_before < position_find <= length_after:
        return alleged_step
    elif position_find <= length_before:
        return find_step(position_find, alleged_step - 1)
    else:
        return find_step(position_find, alleged_step + 1)

with open("input.txt", "r") as f:
    lines = f.readlines()
    seed = lines[0].replace("Seed:", "").strip()
    start = int(re.search(r'\d+', lines[1]).group()) + 100000000000000
    length = int(re.search(r'\d+', lines[2]).group())


def find_source(position):
    incoming_step = int(math.isqrt(2 * position))
    step = find_step(position, incoming_step)
    tail_length = (step * (step - 1)) // 2
    offset_in_block = position - tail_length - len(seed)
    reversed_source = 2 * step - offset_in_block
    if reversed_source <= len(seed):
        return reversed_source
    else:
        return find_source(reversed_source)


result = ""
for i in range(start, start + length):
    result += seed[find_source(i) - 1]

print(result)
