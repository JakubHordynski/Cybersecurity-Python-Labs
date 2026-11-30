hosts = [("web1", "OpenSSL 1.0.1f"), ("web2", "OpenSSL 1.0.1g"), ("web3", "OpenSSL 1.0.1"), ("web4", "OpenSSL 1.0.2k")]
vulnerable = {"1.0.1", "1.0.1a", "1.0.1b", "1.0.1c", "1.0.1d", "1.0.1e", "1.0.1f"}
Version = []
count = 0
for i in hosts:
    Version.append(i[1].split(' ')[1])
for k in Version:
    if k in vulnerable:
        print("Host is vulnerable", k)
        count += 1
    else:
        print("Host is not vulnerable", k)
print("Vulnerable hosts count", count)





