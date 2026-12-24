#Create a Dictionary and Extract Its Values
device = {
    "ip": "192.168.1.10",
    "hostname": "server01",
    "port": 443,
    "status": "CONNECTED"
}

print(device["ip"]) # but if we dont have the value of that key or better worse that key it will cause a key error
print(device["hostname"])
print(device["port"])
print(device["status"])

print(device.get("port", "hehe")) # but this method doesnt create any error
print(device.get("host", "nononono")) # and of we dont give it a respose in case that key doesnt exist it answers by "none".
print(device.get("state"))