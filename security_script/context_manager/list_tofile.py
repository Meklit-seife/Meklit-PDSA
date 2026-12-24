#Write a list of suspicious IP addresses into a file named blocked_ips.txt using a context manager.
from pathlib import Path


suspicious_ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30"
]
folder = Path(__file__).resolve().parent

file_path = folder / "blocked_ip.txt"
with open("blocked_ip.txt", "w") as file:
    for ip in suspicious_ips:
        file.write(ip + "\n")
print("ip addresses are saved")  
print("Saved to:", file_path)      
        # Read the file to verify its contents
