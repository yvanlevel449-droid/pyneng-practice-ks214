import sys

ignore = ["duplex", "alias", "configuration"]
input_file = sys.argv[1]
output_file = sys.argv[2]

with open(input_file, 'r') as f_in, open(output_file, 'w') as f_out:
    for line in f_in:
        line = line.strip()
        if line and not line.startswith('!'):
            should_ignore = False
            for word in ignore:
                if word in line:
                    should_ignore = True
                    break
            if not should_ignore:
                f_out.write(line + '\n')
