attacks_day1 = {"192.168.1.1", "10.0.0.5", "172.16.0.3", "192.168.1.100"}
attacks_day2 = {"10.0.0.5", "172.16.0.3", "192.1688.2.50", "10.0.0.99"}
for ip in attacks_day1:
    if ip in attacks_day2:
        print(ip)