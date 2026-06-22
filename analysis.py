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


# Requests for each complaint type
sorted_complaints = sorted(complaint_count.items(), key=lambda x: x[1], reverse=True)

# Which borough has the most open requests?
open_borough_count = {}
for row in rows:
    if row['resolution_status'] == 'Open':
        key = row['borough']
        if key not in open_borough_count:
            open_borough_count[key] = 0
        open_borough_count[key] += 1
most_open_borough = max(open_borough_count, key=open_borough_count.get)

# Closure rate by borough
closed_borough_count = {}
for row in rows:
    if row['resolution_status'] == 'Closed':
        key = row['borough']
        if key not in closed_borough_count:
            closed_borough_count[key] = 0
        closed_borough_count[key] += 1

# Top 3 boroughs by total number of requests
top_3_boroughs = sorted(requests_borough_count.items(), key=lambda x: (-x[1], x[0]))[:3]

output = ''
output += f"Open requests: {count['Open']}\n"
output += "\n"
output += f"Most common complaint type: {most_common_complaint} ({complaint_count[most_common_complaint]} requests)\n"
output += "\n"
output += "Requests per borough:\n"
for borough in sorted(requests_borough_count):
    output += f"- {borough}: {requests_borough_count[borough]}\n"
output += "\n"
output += "Requests by complaint type:\n"
for complaint, c in sorted_complaints:
    output += f"- {complaint}: {c}\n"
output += "\n"
output += f"Borough with most open requests: {most_open_borough} ({open_borough_count[most_open_borough]} open)\n"
output += "\n"
output += "Closure rate by borough:\n"
for borough in sorted(requests_borough_count):
    total = requests_borough_count[borough]
    closed = closed_borough_count.get(borough, 0)
    rate = (closed / total) * 100
    output += f"- {borough}: {rate:.1f}%\n"
output += "\n"
output += "Top 3 boroughs by total requests:\n"
for i, (borough, total) in enumerate(top_3_boroughs, start=1):
    output += f"{i}. {borough} ({total} requests)\n"
with open ('output.txt', 'w') as f:
    f.write(output)

print('Output saved to output.txt')