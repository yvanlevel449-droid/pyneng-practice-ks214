import subprocess

def ping_ip_addresses(ip_list):
    reachable = []
    unreachable = []
    
    for ip in ip_list:
        result = subprocess.run(['ping', '-c', '3', ip], 
                              stdout=subprocess.DEVNULL, 
                              stderr=subprocess.DEVNULL)
        
        if result.returncode == 0:
            reachable.append(ip)
        else:
            unreachable.append(ip)
    
    return reachable, unreachable
ips = ['8.8.8.8', '10.1.1.1', '192.168.1.1']
print(ping_ip_addresses(ips))
