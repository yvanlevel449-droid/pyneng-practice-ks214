with open('CAM_table.txt', 'r') as f:
    for line in f:
        if 'DYNAMIC' in line:
            parts = line.split()
            vlan = parts[0]
            mac = parts[1]
            port = parts[3]
            print(f"{vlan}\t{mac}\t{port}")
