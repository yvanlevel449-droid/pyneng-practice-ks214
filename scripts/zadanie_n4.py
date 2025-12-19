while True:
    ip = input("Введите IP-адрес в формате 10.0.1.1: ")
    octets = ip.split(".")
    
    if len(octets) != 4:
        print("Неправильный IP-адрес")
        continue
    
    error = False
    for octet in octets:
        if not octet.isdigit():
            error = True
            break
        num = int(octet)
        if num < 0 or num > 255:
            error = True
            break
    
    if error:
        print("Неправильный IP-адрес")
        continue
    
    first_octet = int(octets[0])
    if ip == "255.255.255.255":
        print("local broadcast")
        break
    elif ip == "0.0.0.0":
        print("unassigned")
        break
    elif 1 <= first_octet <= 223:
        print("unicast")
        break
    elif 224 <= first_octet <= 239:
        print("multicast")
        break
    else:
        print("unused")
        break
