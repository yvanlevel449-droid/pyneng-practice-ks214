import sys

filename = sys.argv[1]

with open(filename, 'r') as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith('!'):
            print(line)
