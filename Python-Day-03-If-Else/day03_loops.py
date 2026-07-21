# Day 3 - For and While Loops
# Display network devices and run a simple check counter

devices = ["Switch01", "Router01", "Firewall01"]

print("DEVICE LIST")
print("-" * 30)

for device in devices:
    print(device)

print("\nHEALTH CHECK ATTEMPTS")
print("-" * 30)

attempt = 1

while attempt <= 3:
    print(f"Running health check attempt {attempt}")
    attempt += 1

print("Health checks completed.")