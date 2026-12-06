import csv

total_age = 0
count = 0

with open("data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Convert the text "28" into a math number
        age = int(row["age"])

        # Add to our running total
        total_age = total_age + age

        # Count this person
        count = count + 1

        # This math happens OUTSIDE the loop, after we read all the rows
    average = total_age / count

    print(f"Total people: {count}")
    print(f"Average age: {average}")
      
    