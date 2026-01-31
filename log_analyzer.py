failed_attempts = {}

with open("auth.log", "r") as log_file:
    for line in log_file:
        if "Failed password" in line:
            parts = line.split()
            ip_address = parts[-4]

            if ip_address in failed_attempts:
                failed_attempts[ip_address] += 1
            else:
                failed_attempts[ip_address] = 1

print("Suspicious IP addresses:")
for ip, count in failed_attempts.items():
    if count > 3:
        print(f"{ip} -> {count} failed attempts")
