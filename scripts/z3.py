def unique_network_map(topology):
    unique = {}
    seen = []
    
    for a, b in topology.items():
        if (a, b) not in seen and (b, a) not in seen:
            unique[a] = b
            seen.append((a, b))
    
    return unique
test = {
    ('R1','Eth0/0'): ('SW1','Eth0/1'),
    ('SW1','Eth0/1'): ('R1','Eth0/0'),
    ('R2','Eth0/0'): ('SW1','Eth0/2')
}

print("Было:", test)
print("Стало:", unique_network_map(test))
