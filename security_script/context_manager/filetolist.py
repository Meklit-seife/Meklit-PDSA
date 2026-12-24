#Read a file containing IP addresses line by line and store them in a list, removing newline characters.
ip_adresses=[]
with open("ips.txt","r")as file:
    for line in file:
        ip=line.strip()
        if ip:
         ip_adresses.append(ip)
print(ip_adresses) 
# Read the file to verify its contents
