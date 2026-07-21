memory_usage = 88

print("Checking server Memory usage...")
print(f"Current Memory Usage: {memory_usage}%")

if memory_usage >= 90:
    print("CRITICAL: Memory usage is extremely high!")
elif memory_usage >= 75:
    print("WARNING: Memory usage is elevated.")
else:
    print("Memory usage is normal.")

print("Monitoring complete.")