import os
from pathlib import Path
import re

cwd = os.getcwd()

this_dir = Path(__file__).parent
input_file = this_dir / 'input.txt'

with input_file.open('r') as file:
    line = file.readline().strip()

commands = re.findall(r'\[([^]]*)]', line)

print(commands)

def execute(command: str, input: int) -> int:
    if command.isdigit():
        return int(f'{input}{command}')
    if command.startswith('*'):
        return input * int(command[1:])
    if command.startswith('/'):
        return input // int(command[1:])
    if '->' in command:
        a, b = command.split('->')
        return int(str(input).replace(a, b))
    if command == 'oct':
        return int(f'{input:o}')
    if command == 'bksp':
        return int(str(input)[:-1] or 0)
    raise ValueError(f'Unknown command: {command}')

values = set()

for command1 in commands:
    value1 = execute(command1, 0)
    for command2 in commands:
        value2 = execute(command2, value1)
        for command3 in commands:
            value3 = execute(command3, value2)
            values.add(value3)

# print(values)
print(sum(values))

# while last successfull command < len(commands)
# loop over commands
# execute command on all known values
# add if new + last successful command = 0


values = {0}
last_succes_n_commands_ago = 0
while last_succes_n_commands_ago <= len(commands):
    for command in commands:
        print(f'Executing command: {command} on {len(values)} values')
        found = False
        for value in values.copy():
            result = execute(command, value)
            if result <= 9999 and result not in values:
                values.add(result)
                found = True
        if found:
            print(f'Command {command} added to {len(values)} values')
            last_succes_n_commands_ago = 0
        else:
            print(f'Command {command} did not add to {len(values)} values')
            last_succes_n_commands_ago += 1

print(sum(values))
