# Day 2 - If, Elif, and Else
# Check a server's CPU usage

server_name = "Server01"
cpu_usage = 78

print("SERVER HEALTH CHECK")
print("-" * 30)
print(f"Server    : {server_name}")
print(f"CPU Usage : {cpu_usage}%")

if cpu_usage >= 90:
    print("Status    : Critical")
elif cpu_usage >= 70:
    print("Status    : Warning")
else:
    print("Status    : Normal")