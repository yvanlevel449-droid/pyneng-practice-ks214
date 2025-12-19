def get_int_vlan_map(config_filename):
    access = {}
    trunk = {}
    
    with open(config_filename, 'r') as f:
        interface = ""
        mode = ""
        has_vlan = False
        
        for line in f:
            line = line.strip()
            
            if line.startswith("interface"):
                if interface and mode == "access" and not has_vlan:
                    access[interface] = 1
                
                interface = line.split()[1]
                mode = ""
                has_vlan = False
            
            elif "switchport mode access" in line:
                mode = "access"
            
            elif "switchport mode trunk" in line:
                mode = "trunk"
            
            elif "switchport access vlan" in line:
                if mode == "access" and interface:
                    vlan = int(line.split()[-1])
                    access[interface] = vlan
                    has_vlan = True
            
            elif "switchport trunk allowed vlan" in line:
                if mode == "trunk" and interface:
                    vlans_str = line.split()[-1]
                    vlans_list = [int(v) for v in vlans_str.split(",")]
                    trunk[interface] = vlans_list
        
        if interface and mode == "access" and not has_vlan:
            access[interface] = 1
    
    return (access, trunk)

test_config = """!
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30
!
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 100
!
interface FastEthernet0/3
 switchport mode access
!
interface FastEthernet0/4
 switchport mode access
 switchport access vlan 200
!"""

with open("test_config2.txt", "w") as f:
    f.write(test_config)

access_ports, trunk_ports = get_int_vlan_map("test_config2.txt")
print("Access порты:", access_ports)
print("Trunk порты:", trunk_ports)
