inp = []
ip = []
while True:
    inp.append(input())
    if inp[-1] == "":
        del inp[-1]
        break
k = 0
unique_ip = set()
for i in inp:
    ip = inp[k].split()[2]
    unique_ip.add(ip)
    k += 1
for ip in sorted(unique_ip):
    print(ip)



