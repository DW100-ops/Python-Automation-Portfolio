import json

# Open the JSON file
with open("devices.json", "r") as file:
    devices = json.load(file)

print("Device Inventory")
print("-" * 40)

for device in devices:
   # print(f"Hostname : {device['hostname']}")
   # print(f"IP       : {device['ip']}")
   # print(f"Vendor   : {device['vendor']}")
    print(f"Status   : {device['status']}")
   # print("-" * 40)