failed_count = 0
success_count=0

with open("sample_auth.log", "r") as file:
    for line in file:
        if "Failed password" in line:
            failed_count += 1
        elif'Accepted password' in line:
            success_count += 1
print("Total failed login attempts:", failed_count)
print("Total successful login attempts:", success_count)
