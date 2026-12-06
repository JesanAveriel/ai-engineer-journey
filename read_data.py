# open the file in 'read' mode ('r')
with open("data.csv", "r") as file:
    # Read all the contents into a single string
    content = file.read()

    # Print it to the terminal
    print("Here is the raw data:")
    print(content)