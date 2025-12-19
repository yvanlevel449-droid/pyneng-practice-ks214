access_mode_template = [
    "switchport mode access",
    "switchport access vlan",
    "switchport nonegotiate",
    "spanning-tree portfast",
    "spanning-tree bpduguard enable"
]

port_security_template = [
    "switchport port-security maximum 2",
    "switchport port-security violation restrict",
    "switchport port-security"
]

access_config = {
    "FastEthernet0/12": 10,
    "FastEthernet0/14": 11,
    "FastEthernet0/16": 17
}

def generate_access_config(intf_vlan_mapping, access_template, psecurity=None):
    result = []
    
    for interface, vlan in intf_vlan_mapping.items():
        result.append(f"interface {interface}")
        
        for command in access_template:
            if command.endswith("access vlan"):
                result.append(f"{command} {vlan}")
            else:
                result.append(command)
        
        if psecurity:
            for command in psecurity:
                result.append(command)
    
    return result

print("Без port-security:")
config1 = generate_access_config(access_config, access_mode_template)
for line in config1:
    print(line)

print("\nС port-security:")
config2 = generate_access_config(access_config, access_mode_template, port_security_template)
for line in config2:
    print(line)
