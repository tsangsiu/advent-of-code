file_path = 'input.txt'

with open(file_path, 'r', encoding='utf-8') as file:
    for line in file:
        buttons = line.strip().split()

from itertools import product

# Part 1

button_perms = []
for i in range(0, 4):
    button_perms.extend(product(buttons, repeat=i))

numbers = []

for button_perm in button_perms:
    value = '0'

    for button in button_perm:

        # if button == '[9]':
        #     value = f"{str(int(value))}9"

        # elif button == '[*9]':
        #     value = str(int(value) * 9)

        # elif button == '[/2]':
        #     value = str(int(value) // 2)

        # elif button == '[1->9]':
        #     value = value.replace('1', '9')

        # elif button == '[oct]':
        #     value = oct(int(value))[2:]

        # elif button == '[bksp]':
        #     if len(value) == 1:
        #         value = '0'
        #     else:
        #         value = value[:-1]

        if button == '[*5]':
            value = str(int(value) * 5)
        
        elif button == '[6]':
            value = f"{str(int(value))}6"

        elif button == '[0->9]':
            value = value.replace('0', '9')

        elif button == '[/3]':
            value = str(int(value) // 3)

        elif button == '[1->9]':
            value = value.replace('1', '9')

        elif button == '[bksp]':
            if len(value) == 1:
                value = '0'
            else:
                value = value[:-1]

        elif button == '[oct]':
            value = oct(int(value))[2:]

        elif button == '[*6]':
            value = str(int(value) * 6)

        elif button == '[7]':
            value = f"{str(int(value))}7"

    numbers.append(int(value))

print(sum(sorted(set(numbers))))