import os

folder = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(folder, "log.txt"), "a") as file:
    file.write("User logged in\n")

with open(os.path.join(folder, "log.txt"), "r") as file:
    content = file.read()

print(content)