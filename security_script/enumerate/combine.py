#Given a list of protocol names and a list of port numbers, combine them into a dictionary using zip().
protocols = ["HTTP", "HTTPS", "SSH", "FTP"]
ports = [80, 443, 22, 21]
protocol_ports=dict(zip(protocols,ports))
print(protocol_ports)