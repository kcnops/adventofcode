import os
from pathlib import Path

cwd = os.getcwd()

this_dir = Path(__file__).parent
input_file = this_dir / 'input.txt'

with input_file.open('r') as file:
    line = file.readline().strip()

# roygbv

print(line)

line = (line.replace('r', '1')
        .replace('o', '2')
        .replace('y', '3')
        .replace('g', '4')
        .replace('b', '5')
        .replace('v', '6'))

print(line)

max_pos = 6

cur_pos = 1
distance = 0

for next_pos_str in line:
    next_pos = int(next_pos_str)
    if next_pos <= cur_pos:
         next_pos += max_pos
    distance += next_pos - cur_pos
    cur_pos = int(next_pos_str)

print(distance)

# part 2

cur_pos = 1
distance = 0

int_line = [int(pos) for pos in line]

while len(int_line) > 0:
    if cur_pos in int_line:
        print(f'{max_pos} back to {cur_pos}')
        distance += max_pos
        int_line.remove(cur_pos)
        continue
    for goal_distance in [5,4,3,2,1]:
        goal_pos = cur_pos + goal_distance
        if goal_pos > 6:
            goal_pos -= 6
        if goal_pos in int_line:
            print(f'{goal_distance} towards {goal_pos}')
            distance += goal_distance
            int_line.remove(goal_pos)
            cur_pos = goal_pos
            break

print(distance)

