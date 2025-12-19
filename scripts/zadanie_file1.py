with open('ospf.txt', 'r') as f:
    for line in f:
        line = line.strip()
        if line:
            parts = line.split()
            prefix = parts[0]
            ad_metric = parts[1].strip('[]')
            next_hop = parts[3].rstrip(',')
            last_update = parts[4].rstrip(',')
            interface = parts[5]
            
            print(f"Prefix\t\t{prefix}")
            print(f"AD/Metric\t{ad_metric}")
            print(f"Next-Hop\t{next_hop}")
            print(f"Last update\t{last_update}")
            print(f"Outbound Interface\t{interface}")
            print()
