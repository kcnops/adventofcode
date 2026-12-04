import os
from pathlib import Path

cwd = os.getcwd()

this_dir = Path(__file__).parent
input_file = this_dir / 'input.txt'

with input_file.open('r') as file:
    lines = file.readlines()

count_by_id = {}
for line in lines:
    line = line.strip()
    if line not in count_by_id:
        count_by_id[line] = 0
    count_by_id[line] += 1

# print(count_by_id)

id_by_count = sorted(((count_by_id[id], id) for id in count_by_id), reverse=True)

# print(id_by_count)

n1 = int(id_by_count[0][1])
n2 = int(id_by_count[1][1])
n3 = int(id_by_count[2][1])

print(f'most: {n1*n2*n3}')

# part 2

id_by_count_rev = sorted(((count_by_id[id], id) for id in count_by_id))

# print(id_by_count_rev)

n1 = int(id_by_count_rev[0][1])
n2 = int(id_by_count_rev[1][1])
n3 = int(id_by_count_rev[2][1])

print(f'fewest: {n1*n2*n3}')