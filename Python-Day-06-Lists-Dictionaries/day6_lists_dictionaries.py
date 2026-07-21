# Day 6 - Lists and Dictionaries

devices = ["Router01", "Switch01", "Firewall01", "Server01"]

print("Device Inventory:")

for device in devices:
    print(device)
    print()

print("First device:", devices[0])
print("Second device:", devices[1])
print("Last device:", devices[3])
devices.append("Server02")

print()

print("Updated Inventory:")

for device in devices:
    print(device)
    print()      # Blank line

device = {
    "hostname": "Router01",
    "ip": "192.168.1.1",
    "status": "UP"
}

print(device)

device["status"] = "DOWN"

print()

print("Updated Status:", device["status"])