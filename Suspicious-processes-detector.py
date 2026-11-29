processes = []

while True:
    processes.append(input())
    if processes[-1] == "":
        del processes[-1]
        break

def CPU_check():
    for i in processes:
        k = float(i.split(" ")[2])
        if k >= 80.0:
            print("ALERT CPU", " CPU usage:", str(k) + '%', "   Process:", i.split(" ")[1])

def MEMORY_check():
    for i in processes:
        k = float(i.split(" ")[3])
        if k >= 50.0:
            print("ALERT MEMORY", " MEMORY usage:", str(k) + '%', "   Process:", i.split(" ")[1])

SUSPICIOUS = ['cryptominer', 'keylogger', 'backdoor', 'rootkit']
def NAME_check():
    for i in processes:
        if any(s in i.split(" ")[1].lower() for s in SUSPICIOUS):
            print("ALERT MALWARE   Process:", i.split(" ")[1])

CPU_check()
MEMORY_check()
NAME_check()

# 1012 systemd 0.5 1.2
# 1450 nginx 4.2 3.8
# 2088 cryptominer 94.5 12.0
# 3120 mysqld 15.4 64.2
# 4019 chrome 82.1 28.5
# 5102 keylogger 1.1 0.8
# 6230 python3 9.8 14.1
# 7844 backdoor 2.3 1.5
# 8901 java 45.0 78.9
# 9110 sshd 0.2 0.6