ip_mask = input("Введите IP-адрес и маску в формате X.X.X.X/XX: ")
ip, mask = ip_mask.split("/")
mask = int(mask)

octets = ip.split(".")
bin_ip = "".join([bin(int(octet))[2:].zfill(8) for octet in octets])

network_bin = bin_ip[:mask] + "0" * (32 - mask)

network_octets = [str(int(network_bin[i:i+8], 2)) for i in range(0, 32, 8)]
network_bin_octets = [network_bin[i:i+8] for i in range(0, 32, 8)]

mask_bin = "1" * mask + "0" * (32 - mask)
mask_octets = [str(int(mask_bin[i:i+8], 2)) for i in range(0, 32, 8)]
mask_bin_octets = [mask_bin[i:i+8] for i in range(0, 32, 8)]

print("Network:")
print(f"{network_octets[0]:<8} {network_octets[1]:<8} {network_octets[2]:<8} {network_octets[3]:<8}")
print(f"{network_bin_octets[0]:<8} {network_bin_octets[1]:<8} {network_bin_octets[2]:<8} {network_bin_octets[3]:<8}")
print("\nMask:")
print(f"/{mask}")
print(f"{mask_octets[0]:<8} {mask_octets[1]:<8} {mask_octets[2]:<8} {mask_octets[3]:<8}")
print(f"{mask_bin_octets[0]:<8} {mask_bin_octets[1]:<8} {mask_bin_octets[2]:<8} {mask_bin_octets[3]:<8}")
