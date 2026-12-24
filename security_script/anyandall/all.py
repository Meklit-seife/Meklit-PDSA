#Given a list of port numbers, use all() to check whether every port number is between 1 and 65535.
#all() is a built-in Python function that returns True if every element in an iterable is truthy.
ports = [22, 80, 443, 8080,100000]
valid_ports=all(1<=port<=65535 for port in ports)
print(valid_ports)
#using if
if all(1<=port<=65535 for port in ports):
    print("All ports are valid")
else:
    print("Some ports are invalid")