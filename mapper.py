import sys

for line in sys.stdin:
    line = line.strip()
    data = line.split(",")

    # Skip header
    if data[0] != "patientId":
        try:
            patientId = data[0]
            age = int(data[1])
            disease = data[2]

            # Output: disease as key, age as value
            print(f"{disease}\t{age}")
        
        except:
            continue