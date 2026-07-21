def print_header():
    print("===== Device Status Report =====")

def check_device(name, ip, status):
    print(f"Device {name} at {ip} is {status}")

print_header()
check_device("Switch01", "192.168.1.10", "ONLINE")
check_device("Switch02", "192.168.1.11", "ONLINE")
check_device("Router01", "192.168.1.1", "OFFLINE")
check_device("Firewall01", "192.168.1.254", "ONLINE")
