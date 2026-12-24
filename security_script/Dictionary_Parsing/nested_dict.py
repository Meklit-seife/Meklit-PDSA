#Given a nested dictionary representing network devices, extract all devices running Linux.
devices={
    "device1":{
        "hostname":"server1",
        "ip":"192.168.1.10",
        "os":"linux"
    },
    "device2":{
        "hostname":"office_pc",
        "ip":"192.168.1.20",
        "os":"linux"
    },

    "device3":{
        "hostname": "server02",
        "ip": "192.168.1.30",
        "os": "Linux"
    },
    "device4":{
        "hostname": "laptop01",
        "ip": "192.168.1.40",
        "os": "Windows"
    }
}
linux_devices=[]
for device_name, info in devices.items():
    if info["os"]=="linux":
        linux_devices.append(device_name)
print(linux_devices)