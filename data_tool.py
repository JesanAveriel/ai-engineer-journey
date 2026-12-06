import csv

# 1. Functions: We wrap our logic in 'def' so we can reuse it easily.
def analyze_data(filename):
    total_age = 0
    count = 0
    ages = [] # We will store ages here to easily find the min and max

    #2. ERROR HANDLING: 'try' let us attempt something.
    #If the file is missing, 'except' catches the error instead of crashing.
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader (file)
            for row in reader:
                age = int(row["age"])
                ages.append(age)
                total_age = total_age + age
                count = count + 1
    except FileNotFoundError:
        print(f"Error: Could not find the file '{filename}'.")
        return None

    if count == 0:
        return None

    average = total_age / count
    minimum = min(ages)
    maximum = max(ages)

    return count, average, minimum, maximum

def write_report(count, average, minimum, maximum):
    # 3. WRITING FILES: Using "w" mode creates/overwrites a file and writesto it.
    with open("report.txt", "w") as file:
        file.write("--- DATA REPORT ---\n")
        file.write(f"Total people: {count}\n")
        file.write(f"Average age: {average:.2f}\n") # .2f formats to 2 decimal places
        file.write(f"Minimum age: {minimum}\n")
        file.write(f"Maximum age: {maximum}\n")
    print("✅ Report successfully written to 'report.txt' !")

# --- MAIN PROGRAM ---
filename = "data.csv"
results = analyze_data(filename)

if results:
    count, avg, min_age, max_age = results

    # Print to terminal
    print("--- DATA REPORT ---")
    print(f"Total people: {count}")
    print(f"Average age: {avg}")
    print(f"Minimum age: {min_age}")
    print(f"Maximum age: {max_age}")
  
    # Save to file
    write_report(count, avg, min_age, max_age)

