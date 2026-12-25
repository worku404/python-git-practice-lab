try:
    with open("message.txt", "r") as file:
        content = file.read()

    uppercase_content = content.upper()

    print(uppercase_content)

except FileNotFoundError:
    print("File not found!")