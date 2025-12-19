ignore = ["duplex", "alias", "Current configuration"]

def ignore_command(command, ignore):
    for word in ignore:
        if word in command:
            return True
    return False

def convert_config_to_dict(config_filename):
    result = {}
    current_key = ""
    subcommands = []
    
    with open(config_filename, 'r') as f:
        for line in f:
            line = line.strip()
            
            if not line or line.startswith("!"):
                continue
            
            if ignore_command(line, ignore):
                continue
            
            if not line.startswith(" "):
                if current_key:
                    result[current_key] = subcommands
                
                current_key = line
                subcommands = []
            else:
                subcommands.append(line.strip())
    
    if current_key:
        result[current_key] = subcommands
    
    return result

test_config = """!
version 15.0
service timestamps debug datetime msec
service timestamps log datetime msec
no service password-encryption
hostname sw1
!
interface FastEthernet0/0
 switchport mode access
 switchport access vlan 10
!
interface FastEthernet0/1
 switchport trunk encapsulation dot1q
 switchport trunk allowed vlan 100,200
 switchport mode trunk
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 20
!"""

with open("test_config3.txt", "w") as f:
    f.write(test_config)

config_dict = convert_config_to_dict("test_config3.txt")
for key, value in config_dict.items():
    print(f"{key}: {value}")
