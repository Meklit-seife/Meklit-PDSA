### sets-> way of organizing our data
### characteristics-> unordered, unique elements, Mutable

# 1, Make a new set
ips = {"192.0.2.1", "192.0.2.2", "192.0.2.3", "192.0.2.4", "192.0.2.5"}
for ip in ips:
    print(ip)
# 2, Remove duplicates from a list of IP addresses
#a visitor log may show one address 1,000 times, but you want to know who came.
ips = {"192.0.2.1", "192.0.2.1", "192.0.2.3", "192.0.2.4", "192.0.2.5"}
unique_ips=set(ips)
print(unique_ips)
# 3, add() and Update() methods
ips = {"192.0.2.1"}
ips.add("192.0.2.2") 
ips.update(["192.0.2.3", "192.0.2.4"])   # many items# one item
print(ips)
#remove() and discard()
ips={"192.0.2.1", "192.0.2.2", "192.0.2.3"}
ips.remove("192.0.2.4") # complains if the refered ip is missing 
print(ips)               # we use remove if missing it means smth is wrong but discard if it is okay
ips.discard("192.0.2.4") # does not complain if the refered ip is missing
print(ips)
#in to check if smth is a member of the set 
blocked = {"203.0.113.5", "203.0.113.9"}
ip = "203.0.113.5"
if ip in blocked:
    print("Blocked!")
else:
    print("Allowed")
#Union | to merge two sets 
a = {"abebe.example", "lemma.example"}
b = {"kinfe.example", "tigist.example"}
print(a | b)
c=a.union(b) # another wayy
print(c)
#Intersection & to find common elements
today = {"192.0.2.1", "192.0.2.2"}
yesterday = {"192.0.2.2", "192.0.2.3"}
print(today & yesterday)   # {'192.0.2.2'}
#symmettric difference ^ to find elements that are in either set but not both
old = {"a1f3", "b2c4", "c9d8"}
new = {"a1f3", "b2c4", "ffff"}
print(old ^ new)   # 'c9d8' and 'ffff' to find the files that are changed or removed or added.
# cleaning our set
domains = [" Google.com ", "google.com", "", "   ", "TRALALA.org"]
clean = {d.strip().lower() for d in domains if d.strip()}
print(clean)   # {'google.com', 'TRALALA.org'}