data = []

with open('CAM_table.txt', 'r') as f:
    for line in f:
        if 'DYNAMIC' in line:
            parts = line.split()
            vlan = int(parts[0])
            mac = parts[1]
            port = parts[3]
            data.append((vlan, mac, port))

data.sort()

for vlan, mac, port in data:
    print(f"{vlan}\t{mac}\t{port}")
