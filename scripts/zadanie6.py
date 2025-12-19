network = input("Введите IP-сеть в формате X.X.X.X/XX: ")
ip, mask = network.split("/")
mask = int(mask)

octets = ip.split(".")
bin_octets = [bin(int(octet))[2:].zfill(8) for octet in octets]

mask_bin = "1" * mask + "0" * (32 - mask)
mask_octets = [
    mask_bin[i:i+8] for i in range(0, 32, 8)
]
mask_dec = [int(octet, 2) for octet in mask_octets]

print("Network:")
print(f"{octets[0]:<8} {octets[1]:<8} {octets[2]:<8} {octets[3]:<8}")
print(f"{bin_octets[0]:<8} {bin_octets[1]:<8} {bin_octets[2]:<8} {bin_octets[3]:<8}")
print("\nMask:")
print(f"/{mask}")
print(f"{mask_dec[0]:<8} {mask_dec[1]:<8} {mask_dec[2]:<8} {mask_dec[3]:<8}")
print(f"{mask_octets[0]:<8} {mask_octets[1]:<8} {mask_octets[2]:<8} {mask_octets[3]:<8}")
