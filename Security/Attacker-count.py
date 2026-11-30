examplelogsip = ["10.0.0.1", "192.168.1.5", "10.0.0.1", "192.168.1.5",
                "172.16.0.3", "10.0.0.1", "192.168.1.5", "172.16.0.3"]

CRITICAL = int(input("Critical number of logins: "))

while True:
    examplelogsip.append(input())
    if examplelogsip[-1] == '':
        del examplelogsip[-1]
        break

ip_counts = {}
for ip in examplelogsip:
    ip_counts[ip] = ip_counts.get(ip, 0) + 1
for k, v in ip_counts.items():
    if v > CRITICAL:
        print("ALERT:", k, v)
    else:
        print(k, v)