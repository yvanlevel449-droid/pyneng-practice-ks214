import sys

ignore = ["duplex", "alias", "configuration"]
filename = sys.argv[1]

with open(filename, 'r') as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith('!'):
            should_ignore = False
            for word in ignore:
                if word in line:
                    should_ignore = True
                    break
            if not should_ignore:
                print(line)
