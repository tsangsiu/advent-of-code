file_path = 'input.txt'

with open(file_path, 'r', encoding='utf-8') as file:
    for line in file:
        program = line.strip()

waypts = 'roygbv'

# Part 1

dist_travelled = 0
curr_pos = 0
for char in program:
    next_pos = waypts.index(char)
    if next_pos > curr_pos:
        dist_travelled += (next_pos - curr_pos)
        curr_pos = next_pos
    else:
        dist_travelled += (next_pos + len(waypts) - curr_pos)
        curr_pos = next_pos

print(dist_travelled)

# Part 2

sort_order = {
    'r': 1,
    'o': 6,
    'y': 5,
    'g': 4,
    'b': 3,
    'v': 2,
}

program = ''.join(sorted(program, key=lambda char: sort_order[char]))

dist_travelled = 0
curr_pos = 0
for char in program:
    next_pos = waypts.index(char)
    if next_pos > curr_pos:
        dist_travelled += (next_pos - curr_pos)
        curr_pos = next_pos
    else:
        dist_travelled += (next_pos + len(waypts) - curr_pos)
        curr_pos = next_pos

print(dist_travelled)