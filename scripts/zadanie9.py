access_template = [
    "switchport mode access",
    "switchport access vlan {}",
    "switchport nonegotiate",
    "spanning-tree portfast",
    "spanning-tree bpduguard enable"
]

trunk_template = [
    "switchport trunk encapsulation dot1q",
    "switchport mode trunk",
    "switchport trunk allowed vlan {}"
]

mode = input("Введите режим работы интерфейса (access/trunk): ")
interface = input("Введите тип и номер интерфейса: ")

if mode == "access":
    vlan = input("Введите номер VLAN: ")
    print(f"interface {interface}")
    for command in access_template:
        print(command.format(vlan))
elif mode == "trunk":
    vlans = input("Введите разрешенные VLANы: ")
    print(f"interface {interface}")
    for command in trunk_template:
        print(command.format(vlans))
