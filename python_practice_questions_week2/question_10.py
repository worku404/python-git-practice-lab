def palindrome(original):
    original = str(original)

    rev = []

    for i in range(len(original)-1, -1, -1):
        rev.append(original[i])

    rev_num = "".join(rev)

    if rev_num == original:
        return True
    else:
        return False

num = int(input("Enter number:"))
result = palindrome(num)
print(result)