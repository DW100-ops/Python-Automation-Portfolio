def check_device(device_name):
    if device_name == "Firewall01":
        return "MAINTENANCE"
    if device_name == "Router01":
        return "OFFLINE"
    return "ONLINE"

devices = [
    "Switch01",
    "Router01",
    "Firewall01"
]

for device in devices:
    status = check_device(device)
    print(f"{device}: {status}")
