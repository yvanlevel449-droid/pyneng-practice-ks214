def parse_cdp_neighbors(output):
    result = {}
    lines = output.strip().split('\n')
    
    # Первая строка - имя устройства
    device = lines[0].split('>')[0]
    
    # Остальные строки - соседи
    for line in lines[1:]:
        if line.strip():
            words = line.split()
            neighbor = words[0]
            local_port = words[1] + words[2]
            remote_port = words[5] + words[6]
            
            result[(device, local_port)] = (neighbor, remote_port)
    
    return result

with open('sw1.txt') as f:
    print(parse_cdp_neighbors(f.read()))
