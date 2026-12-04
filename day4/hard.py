
def shortest_period(s):
    min_length = 1
    while min_length < len(s)+1:
        flag = False
        groups = [set() for _ in range(min_length)]
        for i in range(len(s)):
            if s[i] in groups[i % min_length] or s[i] == "?":
                continue
            else:
                groups[i % min_length].add(s[i])
                if len(groups[i % min_length]) > 1:
                    flag = True
                    break
        if flag:
            min_length += 1
        else:
            return min_length
    return -1

with (open("input.txt", "r") as f):
    lines = [line.strip() for line in f.readlines()]
    resulting_barcode = "".join(lines)
    print(shortest_period(resulting_barcode))
