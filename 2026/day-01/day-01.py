file_path = 'input.txt'

id_count = {}
with open(file_path, 'r', encoding='utf-8') as file:
    for line in file:
        id = int(line.strip())

        if id in id_count:
            id_count[id] += 1
        else:
            id_count[id] = 1

# Part 1

common_ids = sorted(id_count, key=lambda x: id_count[x])[-3:]

result = 1
for id in common_ids:
    result *= id

print(result)

# Part 2

least_common_ids = sorted(id_count, key=lambda x: id_count[x])[:3]

result = 1
for id in least_common_ids:
    result *= id

print(result)