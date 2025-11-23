ip_count = {}

file = open("access.log", "r")
for line in file:
    line = line.strip()
    if not line:
        continue

    ip = line.split()[0]

    if ip in ip_count:
        ip_count[ip] += 1
    else:
        ip_count[ip] = 1

file.close()

for ip, count in ip_count.items():
    print(ip + ": " + str(count) + " раз(а)")


sorted_items = sorted(ip_count.items(), key=lambda x: x[1], reverse=True)

top_10 = sorted_items[:10]

output_file = open("top_ips.txt", "w")
for ip, count in top_10:
    output_file.write(ip + ": " + str(count) + "\n")
output_file.close()

print("Топ-10 самых активных IP сохранён в файл top_ips.txt")