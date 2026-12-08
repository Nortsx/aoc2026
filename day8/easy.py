import re

with open("input.txt", "r") as f:
    lines = f.readlines()
    seed = lines[0].replace("Seed:", "").strip()
    start = int(re.search(r'\d+', lines[1]).group())
    length = int(re.search(r'\d+', lines[2]).group())


total_length = int(start) + int(length)
resulting_string = seed

step = 1
while len(resulting_string) <= total_length:
    idx = step - 1
    cut = resulting_string[idx:idx+step][::-1]
    print(cut)
    step += 1
    resulting_string = resulting_string + cut

print(resulting_string)

print(resulting_string[start - 1:length + start - 1])