attempt = 1

while attempt <= 3:
    print(f"Pinging server... Attempt {attempt}")

    if attempt == 2:
        print("Server still unreachable")

    attempt += 1

print("Finished checking.")
