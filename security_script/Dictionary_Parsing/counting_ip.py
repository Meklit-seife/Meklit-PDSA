#Given a list of IP addresses, create a dictionary counting how many times each IP appears.
ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10",
    "192.168.1.30",
    "192.168.1.20",
    "192.168.1.10"
]

ip_counts={}
for ip in ips:
     if ip in ip_counts:
         ip_counts[ip]=ip_counts[ip]+1
     else:
         ip_counts[ip]=1
print(ip_counts)  

# another way with gets()
ip_counts={}
for ip in ips:
    ip_counts[ip] = ip_counts.get(ip, 0) + 1
print(ip_counts)   