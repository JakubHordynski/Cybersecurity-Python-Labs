host = input("Enter the host: ")
ports_raw = input("Enter the ports: ").strip('[](){} ').split(',')
ports = []

for i in ports_raw:
    if i.strip():
        ports.append(int(i))

def port_scanner(host, port):
    """Scanner simulation - in real life script: socket.connect_ex((host, port))"""
    open_ports = [22, 80, 443, 3306, 8080]
    return "Open" if port in open_ports else "Closed"

def host_scanner(host, ports):
    number = 0
    print("Scanning host: ", host)
    print('-'*30)
    for port in ports:
        status = port_scanner(host, port)
        print("Port ", port,": ", status)
        if status == 'Open':
            number += 1
    print("Found " + str(number) + " open ports")

host_scanner(host, ports)