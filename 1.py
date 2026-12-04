import math

data = {}

with open("input.txt") as f:
    for line in f:
        x = data.setdefault(int(line), 0)
        data[int(line)] = x + 1

sorted_data = sorted(list(data), key=lambda x: data[x], reverse=True)

part_1 = math.prod(sorted_data[:3])
print(f"{part_1=}")

part_2 = math.prod(sorted_data[-3:])
print(f"{part_2=}")