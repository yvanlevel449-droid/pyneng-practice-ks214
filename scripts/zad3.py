def parse_cdp_neighbors(output):
    result = {}
    lines = output.strip().split('\n')
    
    device = lines[0].split('>')[0]
    
    for line in lines[1:]:
        if line.strip():
            words = line.split()
            result[(device, words[1] + words[2])] = (words[0], words[5] + words[6])
    
    return result

def create_network_map(files):
    network = {}
    
    for filename in files:
        with open(filename) as f:
            network.update(parse_cdp_neighbors(f.read()))
    
    return network

def unique_network_map(topology):
    unique = {}
    seen = []
    
    for a, b in topology.items():
        if (a, b) not in seen and (b, a) not in seen:
            unique[a] = b
            seen.append((a, b))
    
    return unique
test = {
    ('R1', 'Eth0/0'): ('SW1', 'Eth0/1'),
    ('SW1', 'Eth0/1'): ('R1', 'Eth0/0'),
    ('R2', 'Eth0/0'): ('SW1', 'Eth0/2')
}

print("Было:", test)
print("Стало:", unique_network_map(test))
