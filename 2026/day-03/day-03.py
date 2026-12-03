file_path = 'input.txt'

map = []
with open(file_path, 'r', encoding='utf-8') as file:
    for line in file:
        map.append(line.strip())

# Part 1
count = 0
for y, layer in enumerate(map[:-1]):
    for x, pt in enumerate(layer[:-1]):
        for x_span in range(x + 1, len(layer)):
            if map[y][x] == '#' and map[y][x_span] == '#':
                side = x_span - x

                if y + side < len(map):
                    if map[y + side][x] == '#' and map[y + side][x + side] == '#':
                        count += 1

print(count)