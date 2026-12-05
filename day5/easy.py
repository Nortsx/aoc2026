import itertools
import re

def append(number, resulting_num) -> int:
    if resulting_num == 0:
        return number
    else:
        return resulting_num*10 + number

def multiply(number, resulting_num) -> int:
    return resulting_num * number

def divide(number, resulting_num) -> int:
    return resulting_num // number

def replace(number_from, number_to, resulting_num:int) -> int:
    digits = []
    replaced_number = 0
    if resulting_num == 0:
        if number_from == 0:
            return number_to

    while resulting_num > 0:
        digits.append(resulting_num % 10)
        resulting_num //= 10

    for idx, digit in enumerate(digits):
        if digit == number_from:
            replaced_number += number_to*pow(10,idx)
        else:
            replaced_number += digit*pow(10,idx)
    return replaced_number

def octal(resulting_num:int) -> int:
    octal_num = 0
    current_pow = 0
    while resulting_num > 0:
        octal_num += (resulting_num % 8)*pow(10, current_pow)
        resulting_num //= 8
        current_pow += 1
    return octal_num

def backspace(resulting_num) -> int:
    if resulting_num < 10:
        return 0
    else:
        return resulting_num // 10


def parse_cmd(num:int, line: str) -> int:
    replace_line = re.compile(r"\[(\d)->(\d)]")
    divide_line = re.compile(r"\[\/(\d)]")
    multiply_line = re.compile(r"\[\*(\d)]")
    append_line = re.compile(r"\[(\d)]")
    if line == "[bksp]":
        return backspace(num)
    elif line == "[oct]":
        return octal(num)
    elif re.match(replace_line, line):
        match = re.match(replace_line, line)
        return replace(int(match.groups()[0]), int(match.groups()[1]), num)
    elif re.match(divide_line, line):
        match = re.match(divide_line, line)
        return divide(int(match.groups()[0]), num)
    elif(re.match(multiply_line, line)):
        match = re.match(multiply_line, line)
        return multiply(int(match.groups()[0]), num)
    else:
        match = re.match(append_line, line)
        return append(int(match.groups()[0]), num)


with (open("input.txt", "r") as f):
    line = f.readline().strip()
    cmds = line.split(" ")

    unique_numbers = set()
    for cmd in cmds:
        result = 0
        unique_numbers.add(parse_cmd(result, cmd))

    for combo in itertools.product(cmds, repeat=2):
        result = 0
        unique_numbers.add(parse_cmd(parse_cmd(result, combo[0]), combo[1]))

    for combo in itertools.product(cmds, repeat=3):
        result = 0
        unique_numbers.add(parse_cmd(parse_cmd(parse_cmd(result, combo[0]), combo[1]), combo[2]))

    print(sum(unique_numbers))
