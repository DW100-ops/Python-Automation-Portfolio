with open("switch_log.txt", "r") as logfile:

    error_count = 0
    warning_count = 0
    info_count = 0

    print("----- Log Analysis -----\n")

    for line in logfile:

        line = line.strip()

        print(line)

        if "ERROR" in line:
            error_count += 1

        elif "WARNING" in line:
            warning_count += 1

        elif "INFO" in line:
            info_count += 1

print("\n----- Summary -----")

print(f"Errors   : {error_count}")
print(f"Warnings : {warning_count}")
print(f"Info     : {info_count}")