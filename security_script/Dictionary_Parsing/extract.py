#Extracting Failed Login IP Addresses
logins = [
    {"ip": "192.168.1.10", "status": "SUCCESS"},
    {"ip": "192.168.1.20", "status": "FAILED"},
    {"ip": "192.168.1.30", "status": "SUCCESS"},
    {"ip": "192.168.1.40", "status": "FAILED"}
]
failed_ips=[]
for login in logins:
    if login["status"]=="FAILED":
        failed_ips.append(login["ip"])
print(failed_ips)