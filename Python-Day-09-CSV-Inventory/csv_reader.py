import csv

with open("device_inventory.csv", "r") as file:

    reader = csv.reader(file)

    next(reader)

    print("----- Device Inventory -----\n")

    for row in reader:

        hostname = row[0]
        ip = row[1]
        location = row[2]

        print(f"Hostname : {hostname}")
        print(f"IP        : {ip}")
        print(f"Location  : {location}")
        print("---------------------------")