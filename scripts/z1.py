def parse_cdp_neighbors(output):
    lines = output.strip().split('\n')
    device = lines[0].split('>')[0]
    result = {}
    
    for line in lines[1:]:
        if line.strip():
            parts = line.split()
            if len(parts) >= 6:
                neighbor = parts[0]
                local_port = parts[1] + parts[2]
                remote_port = parts[-2] + parts[-1]
                result[(device, local_port)] = (neighbor, remote_port)
    
    return result

with open('test.txt', 'w') as f:
    f.write("""SW1>show cdp neighbors
R1 Eth 0/1 122 R S I 2811 Eth 0/0
R2 Eth 0/2 143 R S I 2811 Eth 0/0""")

with open('test.txt') as f:
    print(parse_cdp_neighbors(f.read()))
