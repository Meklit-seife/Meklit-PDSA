#Given a list of IP addresses, use `enumerate()` to print each IP alongside its position, starting from 1.
#enumerate() is a built-in Python function that lets us loop through a collection while keeping track of each item's position.
ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30",
    "192.168.1.40"
]
for position, ip in enumerate(ips,start=1):
    print(position,ip)