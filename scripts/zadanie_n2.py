ip = input("Введите IP-адрес в формате 10.0.1.1: ")
first_octet = int(ip.split(".")[0])

if ip == "255.255.255.255":
    print("local broadcast")
elif ip == "0.0.0.0":
    print("unassigned")
elif 1 <= first_octet <= 223:
    print("unicast")
elif 224 <= first_octet <= 239:
    print("multicast")
else:
    print("unused")
