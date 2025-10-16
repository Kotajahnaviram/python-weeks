with open("data.txt", "w") as file:
    file.write("Hello\n")
    file.write("This is a text file.\n")
# Read from a .txt file
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
