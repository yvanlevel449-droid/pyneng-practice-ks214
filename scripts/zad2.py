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
            data = f.read()
            network.update(parse_cdp_neighbors(data))
    
    return network

result = create_network_map(['f1.txt', 'f2.txt'])
print(result)
