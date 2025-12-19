def parse_cdp_neighbors(output):
    lines = output.strip().split('\n')
    device = lines[0].split('>')[0]
    result = {}
    
    for line in lines[1:]:
        if line.strip():
            parts = line.split()
            if len(parts) >= 6:
                result[(device, parts[1] + parts[2])] = (parts[0], parts[-2] + parts[-1])
    
    return result

def create_network_map(files):
    total = {}
    for fname in files:
        with open(fname) as f:
            total.update(parse_cdp_neighbors(f.read()))
    return total

with open('f1.txt', 'w') as f:
    f.write("SW1>show cdp neighbors\nR1 Eth 0/1 122 R S I 2811 Eth 0/0")

with open('f2.txt', 'w') as f:
    f.write("R1>show cdp neighbors\nSW1 Eth 0/0 124 R S I 2960 Eth 0/1")

print(create_network_map(['f1.txt', 'f2.txt']))
