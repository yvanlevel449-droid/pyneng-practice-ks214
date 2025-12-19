trunk_mode_template = [
    "switchport mode trunk",
    "switchport trunk native vlan 999",
    "switchport trunk allowed vlan"
]

trunk_config = {
    "FastEthernet0/1": [10, 20, 30],
    "FastEthernet0/2": [11, 30],
    "FastEthernet0/4": [17]
}

def generate_trunk_config(intf_vlan_mapping, trunk_template):
    result = []
    
    for interface, vlans in intf_vlan_mapping.items():
        result.append(f"interface {interface}")
        
        for command in trunk_template:
            if command.endswith("allowed vlan"):
                vlan_str = ",".join(str(v) for v in vlans)
                result.append(f"{command} {vlan_str}")
            else:
                result.append(command)
    
    return result

config = generate_trunk_config(trunk_config, trunk_mode_template)
for line in config:
    print(line)
