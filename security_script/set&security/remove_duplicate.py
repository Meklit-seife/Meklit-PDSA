#Remove duplicate IP addresses from a list using a set.
ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10",
    "192.168.1.30",
    "192.168.1.20",
    "192.168.1.40"
]
unique_ips = set(ips)

print(unique_ips)