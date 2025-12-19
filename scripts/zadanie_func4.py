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
    result = {}
    
    for interface, vlans in intf_vlan_mapping.items():
        commands = []
        
        for cmd in trunk_template:
            if cmd.endswith("allowed vlan"):
                vlans_str = ",".join(str(v) for v in vlans)
                commands.append(f"{cmd} {vlans_str}")
            else:
                commands.append(cmd)
        
        result[interface] = commands
    
    return result

config = generate_trunk_config(trunk_config, trunk_mode_template)
for interface, commands in config.items():
    print(f"interface {interface}")
    for cmd in commands:
        print(f" {cmd}")
    print()
