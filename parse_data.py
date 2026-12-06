import csv


with open("data.csv", "r") as file:
    # DictReader automatically turns each row into a dictionary
    reader = csv.DictReader(file)

    # Loop through each row
    for row in reader:
        # Extract specific columns by their header name
        name = row["name"]
        job = row["occupation"]

        print(f"{name} works as a {job}.")