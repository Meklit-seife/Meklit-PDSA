#Given a set of incoming IP addresses and a set of blocked IP addresses, find all incoming addresses that are not blocked.
incoming_ips = {
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30",
    "192.168.1.40"
}
blocked_ips = {
    "192.168.1.20",
    "192.168.1.40"
}

allowed_ips = incoming_ips - blocked_ips

print(allowed_ips)  # or use print(incoming_ips.difference(blocked_ips))