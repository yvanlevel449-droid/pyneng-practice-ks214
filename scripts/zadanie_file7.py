vlan_input = input("Enter VLAN number: ")
vlan_input = int(vlan_input)

data = []

with open('CAM_table.txt', 'r') as f:
    for line in f:
        if 'DYNAMIC' in line:
            parts = line.split()
            vlan = int(parts[0])
            mac = parts[1]
            port = parts[3]
            if vlan == vlan_input:
                data.append((vlan, mac, port))

data.sort()

for vlan, mac, port in data:
    print(f"{vlan}\t{mac}\t{port}")
