count = int(input())
ip = []
ip_public = []
ip_private = []
for i in range(count):
    ip.append(input())
for k in ip:
    if k.startswith("10.") or k.startswith("192.168."):
        ip_private.append(k)
    elif k.startswith("172.") and int(k.split(".")[1]) in range(16,32):
        ip_private.append(k)
    else:
        ip_public.append(k)
print("Public IP: ",ip_public)
print("Private IP: ",ip_private)