server_a = {
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30"
}

server_b = {
    "192.168.1.20",
    "192.168.1.30",
    "192.168.1.40"
}
common_ips = server_a & server_b
print(common_ips)