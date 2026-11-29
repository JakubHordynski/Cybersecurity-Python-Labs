def converter(ip):
    octets = ip.split('.')
    if len(octets) != 4:
        print("Invalid IP")
        return

    for i in octets:
        if int(i) < 0 or int(i) > 255:
            print("Invalid IP")
            return

    p1 = int(octets[0]) * 256 ** 3
    p2 = int(octets[1]) * 256 ** 2
    p3 = int(octets[2]) * 256 ** 1
    p4 = int(octets[3])
    return p1 + p2 + p3 + p4

ip = input("Enter IP: ")
result = converter(ip)
if result is not None:
    print(result)