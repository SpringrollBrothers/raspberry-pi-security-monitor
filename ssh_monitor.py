failed_count = 0
success_count=0
failed_ips = {}
with open("sample_auth.log", "r") as file:
    for line in file:
        if "Failed password" in line:
            failed_count += 1
            parts = line.split()
            ip_index = parts.index('from') + 1
            ip = parts[ip_index]
            if ip in failed_ips:
                failed_ips[ip] += 1
            else:
                failed_ips[ip] = 1
            
        elif 'Accepted password' in line:
            success_count += 1
print("Total failed login attempts:", failed_count)
print("Total successful login attempts:", success_count)
print(failed_ips)
