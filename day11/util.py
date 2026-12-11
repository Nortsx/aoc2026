import re


def read_instructions_list():
    plus_line = re.compile(r"acc \+ (-?)(\d+).*")
    minus_line = re.compile(r"(-?)(\d+) - acc.*")
    if_line = re.compile(r".*if acc (>|<) (-?)(\d+)")

    instructions = []
    with open('input.txt', 'r') as f:
        for line in f:
            instruction = ['', 0, ()]
            instruction_line = line.strip()
            instruction_line = instruction_line.replace('acc = ', '')
            print(instruction_line)
            if instruction_line.find('acc + ') != -1:
                instruction[0] = '+'
                sign, arg = plus_line.search(instruction_line).groups()
                instruction[1] = int(arg)
                if sign == '-':
                    instruction[1] = -1 * int(arg)
            if instruction_line.find('- acc') != -1:
                instruction[0] = '-'
                sign, arg = minus_line.search(instruction_line).groups()
                instruction[1] = int(arg)
                if sign == '-':
                    instruction[1] = -1 * int(arg)
            if instruction_line.find('if') != -1:
                comparison, sign, arg = if_line.search(instruction_line).groups()
                number_to_compare_to = int(arg)
                if sign == '-':
                    number_to_compare_to = -1 * int(arg)
                instruction[2] = (comparison, number_to_compare_to)

            instructions.append(instruction)
    return instructions