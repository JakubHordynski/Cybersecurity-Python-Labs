register = []
while True:
    register.append(input())
    if register[-1] == '':
        del register[-1]
        break
dict = {}
open = []
closed = []
dangerous_ports = []
for i in register:
    if i.split(' ')[2] == 'OPEN':
        dict['OPEN'] = dict.get('OPEN', 0) +1
        open.append(i)
        if int(i.split(' ')[0]) > 1024:
            dangerous_ports.append(i.split(' ')[0:2])
    elif i.split(' ')[2] == 'CLOSED':
        dict['CLOSED'] = dict.get('CLOSED', 0) +1
        closed.append(i)
print("Opened: ",dict['OPEN'])
print("Closed: ",dict['CLOSED'])
print("Ports opened: ")
for k in open:
    print('   ',k.split(' ')[0:2])
print("Ports closed: ")
for k in closed:
    print('   ',k.split(' ')[0:2])
print("Dangerous ports: ")
for k in dangerous_ports:
    print('   ',k)