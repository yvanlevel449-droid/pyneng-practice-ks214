def print_ip_table(reachable, unreachable):
    print("Reachable    Unreachable")
    print("-----------  -----------")
    
    max_len = max(len(reachable), len(unreachable))
    
    for i in range(max_len):
        reach = reachable[i] if i < len(reachable) else ""
        unreach = unreachable[i] if i < len(unreachable) else ""
        print(f"{reach:12} {unreach:12}")

# Тест
reach = ['10.1.1.1', '10.1.1.2', '10.1.1.9']
unreach = ['10.1.1.7', '10.1.1.8']
print_ip_table(reach, unreach)
