def integer_sqrt(x):
    result = 0

    while (result + 1) * (result + 1) <= x:
        result += 1

    return result


num = int(input("Enter a non-negative integer: "))

answer = integer_sqrt(num)

print("Integer square root:", answer)
