rules = []
while True:
    rules.append(input("Rules: "))
    if rules[-1] == '':
        del rules[-1]
        break

IPToRoute = input("IP to route: ")
Together = ''

for i in IPToRoute.split('.'):
    Together += format(int(i), '08b')

PrefixANDIP = {}
Remember = {}

for k in rules:
    Network = k.split(' ')[0]
    Gateway = k.split(' ')[1]
    CIDR = int(Network.split('/')[1])
    IP = ''
    for j in Network.split('/')[0].split('.'):
        IP += format(int(j), '08b')
    PrefixANDIP[(IP, CIDR)] = Gateway
    Remember[(IP, CIDR)] = k

BetterCIDR = -1
BestRoute = None

for (IP, CIDR), Gateway in PrefixANDIP.items():
    if Together[:CIDR] == IP[:CIDR]:
        if CIDR > BetterCIDR:
            BetterCIDR = CIDR
            BestRoute = (IP, CIDR)

if BestRoute is not None:
    print("Routing through: ", Remember[BestRoute])
else:
    print("No route")

