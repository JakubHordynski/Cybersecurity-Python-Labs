events = []
while True:
    events.append(input())
    if events[-1] == "":
        del events[-1]
        break
# IP PORT_DST PROTOCOL PACKET_SIZE

def check_BruteForceSSH():
    dict = {}
    for i in events:
        if i.split(" ")[1] == "22":
            dict[i.split(" ")[0]] = dict.get(i.split(' ')[0], 0) + 1
            if dict[i.split(" ")[0]] == 10:
                print("ALERT BRUTE FORCE ATTACK IP: ", i.split(" ")[0])

def check_LARGEPACKET():
    for i in events:
        if int(i.split(" ")[3]) > 1000:
            print("ALERT LARGE PACKET: ", i.split(" ")[3], i.split(" ")[0])

def check_PORTSCAN():
    dict = {}
    for i in events:
        dict[i.split(" ")[0]] = dict.get(i.split(" ")[0], 0) + 1
        if dict[i.split(" ")[0]] == 20:
            print("ALERT PORT SCAN: ", i.split(" ")[0])


def check_RDP():
    for i in events:
        if i.split(" ")[2] == "RDP" and int(i.split(" ")[1]) == 3389:
            print("ALERT RDP: ", i.split(" ")[0])

check_BruteForceSSH()
check_LARGEPACKET()
check_PORTSCAN()
check_RDP()