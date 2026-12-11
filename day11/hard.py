# ranges instead of single numbers
# split ranges on conditions, merge overlapping ranges with counts
from day11.util import read_instructions_list

instructions = read_instructions_list()

INF = 10 ** 30
TARGET = 2026


def apply_operation(instruction, low, high):
    # + shifts the range, - mirrors it (so the ends swap)
    if instruction[0] == '+':
        return low + instruction[1], high + instruction[1]
    return instruction[1] - high, instruction[1] - low


def split_range(condition, low, high):
    # returns (part where the instruction runs, part where it doesn't)
    # a part is None if it's empty
    comparison, threshold = condition
    if comparison == '<':
        runs = (low, min(high, threshold - 1))
        stays = (max(low, threshold), high)
    else:
        runs = (max(low, threshold + 1), high)
        stays = (low, min(high, threshold))
    if runs[0] > runs[1]:
        runs = None
    if stays[0] > stays[1]:
        stays = None
    return runs, stays


def merge_ranges(ranges):
    # ranges may overlap; turn them into non-overlapping ranges with summed counts
    # each range adds its count at `low` and removes it right after `high`
    changes = {}
    for low, high, count in ranges:
        changes[low] = changes.get(low, 0) + count
        changes[high + 1] = changes.get(high + 1, 0) - count

    merged = []
    points = sorted(changes)
    current = 0
    for i in range(len(points) - 1):
        current += changes[points[i]]
        if current > 0:
            merged.append((points[i], points[i + 1] - 1, current))
    return merged


def run_instruction(instruction, ranges):
    new_ranges = []
    for low, high, count in ranges:
        if len(instruction[2]) == 0:
            new_low, new_high = apply_operation(instruction, low, high)
            new_ranges.append((new_low, new_high, count))
        else:
            runs, stays = split_range(instruction[2], low, high)
            if runs is not None:
                new_low, new_high = apply_operation(instruction, runs[0], runs[1])
                new_ranges.append((new_low, new_high, count))
            if stays is not None:
                new_ranges.append((stays[0], stays[1], count))
    return merge_ranges(new_ranges)


ranges = [(-INF, INF, 1)]
for instruction in instructions:
    ranges = run_instruction(instruction, ranges)

answer = 0
for low, high, count in ranges:
    if low <= TARGET <= high:
        answer = count
print(answer)