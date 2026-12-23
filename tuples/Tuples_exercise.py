#A tuple protects a group of facts that belong together.
#like birthdays connection record or login event it is like an id card 
### characteristics: 
# Ordered & indexed
# Immutable
#Allows duplicates
#Iterable & combinable
#Heterogeneous -> allow different data types together as long as they are separated by commas

#create a tuple
from itertools import count


ports = (22, 53, 80, 443, 3389)
print(ports)
one = (443,)
print(type(one))  #this is tuple
oneo=(22)
print(type(oneo)) #this is int
#indexing
print(ports[0])    # 22   (first)
print(ports[2])    # 80   (third)
print(ports[-1])   # 3389 (last)
#slicing-> looking at only the latest few entries
nums = (21, 22, 23, 25, 53, 80, 110, 143, 443, 3389)
print(nums[:5])    # (21, 22, 23, 25, 53)
print(nums[-3:])   # (143, 443, 3389)
#dare to change a tuple and it will cause an index error
ports[0] = 8080  # This will cause a TypeError
#Combine tuples
web = (80, 443)
remote = (22, 3389)
both = web + remote
print(both, len(both))   # (80, 443, 22, 3389) 4
#count() and index()  -> many failed logins may mean someone is guessing a password.
events = ("ok", "fail", "fail", "ok", "fail")
print(events.count("fail"))   # 3
print(events.index("fail"))   # 1  (first one)
#Tuple → list → tuple
temp = list(web)
temp.append(8080)
web = tuple(temp)
print(web)   # (80, 443, 8080)
#unpacking a tuple
ip, port, protocol = ("192.0.2.10", 443, "TCP")
print(ip, port, protocol) 