import os
from pathlib import Path

cwd = os.getcwd()

this_dir = Path(__file__).parent
input_file = this_dir / 'input.txt'

with input_file.open('r') as file:
    lines = file.readlines()

options = ['r', 'o', 'y', 'g', 'b', 'v']

def does_it_print(instruction, barcode) -> bool:
    len_instruction = len(instruction)
    for char_pos in range(len(barcode)):
        instruction_pos = char_pos % len_instruction
        if barcode[char_pos] != instruction[instruction_pos]:
            return False
    return True

def my_split(line: str, n: int) -> list[str]:
    splits = []
    for start in range(0, len(line), n):
        splits.append(line[start:start + n])
    return splits

n_instructions = 0

for line in lines:
    line = line.strip()
    # print(f'Solving {line}')
    len_line = len(line)
    for len_instruction in range(1, len_line):
        # print(f'Trying instruction length {len_instruction}')
        splits = my_split(line, len_instruction)
        for pos in range(len_instruction):
            characters_set = {split[pos] for split in splits if len(split) > pos and split[pos] != '?'}
            if len(characters_set) > 1:
                # won't work so break to next len_instruction
                break
        else:
            # print(f'{len_instruction} should work')
            n_instructions += len_instruction
            break
    else:
        # print(f'Nothing works, so {len_line}')
        n_instructions += len_line

print(n_instructions)

# part 2

actual_line = ''
for line in lines:
    actual_line += line.strip()

n_instructions = 0

print(f'Solving {actual_line}')
len_line = len(actual_line)
for len_instruction in range(1, len_line):
    # print(f'Trying instruction length {len_instruction}')
    splits = my_split(actual_line, len_instruction)
    for pos in range(len_instruction):
        characters_set = {split[pos] for split in splits if len(split) > pos and split[pos] != '?'}
        if len(characters_set) > 1:
            # won't work so break to next len_instruction
            break
    else:
        print(f'{len_instruction} should work')
        n_instructions += len_instruction
        break
else:
    print(f'Nothing works, so {len_line}')
    n_instructions += len_line

print(n_instructions)

