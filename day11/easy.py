import re

from day11.util import read_instructions_list

instructions = read_instructions_list()

acc = 2026

for instruction in instructions:
    if len(instruction[2]) != 0:
        comp = instruction[2][0]
        if comp == '>':
            if acc <= instruction[2][1]:
                continue
        if comp == '<':
            if acc >= instruction[2][1]:
                continue

    if instruction[0] == '+':
        acc += instruction[1]

    if instruction[0] == '-':
        acc = instruction[1] - acc

print(acc)
