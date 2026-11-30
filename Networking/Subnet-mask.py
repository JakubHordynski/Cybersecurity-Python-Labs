CIDR = int(input())
bits = "1" * CIDR + "0" * (32 - CIDR)
mask = ''
for i in range(0,32,8):
    mask += str(int(bits[i:i+8],2)) + '.'
print(mask[:-1])