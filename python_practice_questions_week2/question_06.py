valid_sales = []
total = 0

with open("sales.txt", "r") as file:

    for line in file:
        try:
            number = int(line.strip())

            valid_sales.append(number)

            total = total+ number

        except ValueError:
            continue

print("Valid sales:", valid_sales)
print("The total value is:", total)
