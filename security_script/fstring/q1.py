#Given variables ip, port, and status, use an f-string to produce the following output:
#An f-string is a way of creating text in Python while inserting variables or expressions directly into it.
ip = "192.168.1.10"
port = 443
status = "SUCCESS"
print(f"connection from {ip}:{port}--{status}")
#print("Connection from " + ip + ":" + str(port) + " - " + status)