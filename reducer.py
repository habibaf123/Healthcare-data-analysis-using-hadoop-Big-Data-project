import sys

current_disease = None
total_age = 0
count = 0

for line in sys.stdin:
    line = line.strip()
    disease, age = line.split("\t")
    age = int(age)

    if current_disease == disease:
        total_age += age
        count += 1
    else:
        if current_disease:
            avg_age = total_age / count
            print(f"{current_disease}\tCount:{count}\tAvgAge:{avg_age}")

        current_disease = disease
        total_age = age
        count = 1

# Last record
if current_disease:
    avg_age = total_age / count
    print(f"{current_disease}\tCount:{count}\tAvgAge:{avg_age}")