import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Age", "Grade"])
    writer.writerow(["Shri", 17, 12])
    writer.writerow(["Shrinikaa", 14, 9])
    writer.writerow(["Sadhana", 9, 3])

with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(f'Name: {row[0]}')
        print(f'Age: {row[1]}')
        print(f'Grade: {row[2]}')
        print("-----------------------------")