import csv

rows = []

with open('nyc_311_requests.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

# How many Open requests are in the dataset?
count = {}
for row in rows:
    key = row['resolution_status']
    if key not in count:
        count[key] = 0
    count[key] += 1

# What is the most common complaint type?
complaint_count = {}
for row in rows:
    key = row['complaint_type']
    if key not in complaint_count:
        complaint_count[key] = 0
    complaint_count[key] += 1
most_common_complaint = max(complaint_count, key=complaint_count.get)

# Requests per borough
requests_borough_count = {}

for row in rows:
    key = row['borough']
    if key not in requests_borough_count:
        requests_borough_count[key] = 0
    requests_borough_count[key] += 1


output = ''
output += f"Open requests: {count['Open']}\n"
output += "\n"
output += f"Most common complaint type: {most_common_complaint} ({complaint_count[most_common_complaint]} requests)\n"
output += "\n"
output += "Requests per borough:\n"
for borough in sorted(requests_borough_count):
    output += f"- {borough}: {requests_borough_count[borough]}\n"

with open ('output.txt', 'w') as f:
    f.write(output)

print('Output saved to output.txt')