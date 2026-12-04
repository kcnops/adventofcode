import os
from pathlib import Path

cwd = os.getcwd()

this_dir = Path(__file__).parent
input_file = this_dir / 'input.txt'

with input_file.open('r') as file:
    grid = file.readlines()

n = len(grid)

squares = 0

for row in range(n):
    for col in range(n):
        if grid[row][col] != '#':
            continue
        if row == n or col == n:
            continue
        possible_extra = n - max(row, col)
        for extra in range(1, possible_extra):
            if grid[row][col+extra] == '#' and grid[row+extra][col] == '#' and grid[row+extra][col+extra] == '#':
                # print(f'Found square at {row}, {col} with size {extra}')
                squares += 1

print(squares)

# part 2

all_squares = 0

for row in range(n):
    for col in range(n):
        if grid[row][col] != '#':
            continue
        if row == n or col == n:
            continue
        possible_extra = n - max(row, col)
        for extra in range(1, possible_extra):
            if grid[row][col+extra] == '#' and grid[row+extra][col] == '#' and grid[row+extra][col+extra] == '#':
                print(f'Found square at {row}, {col} with size {extra}')
                all_squares += 1
        for o_row in range(row+1,n):
            extra_row = o_row - row
            for o_col in range(col+1, n):
                extra_col = o_col - col
                if grid[row+extra_row][col+extra_col] != '#':
                    continue
                if row+extra_col < n and col-extra_row >= 0:
                    if grid[row+extra_col][col-extra_row] == '#':
                        if row+extra_row+extra_col < n and col+extra_col-extra_row >= 0 and col+extra_col-extra_row < n:
                            if grid[row+extra_row+extra_col][col+extra_col-extra_row] == '#':
                                print(f'Found square at {row},{col} to {extra_row},{extra_col}')
                                all_squares += 1

print(all_squares)


