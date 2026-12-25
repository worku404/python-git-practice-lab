num = 0 
discount = False
num = int(input("how many products are you buying? "))

if(num > 3):
    print("Discount applied")
else:
    print("No discount")
################################################
################################################
################################################
prices = [120, 45, 300, 85, 150]

def filter_prices(list1):
    list2 = []
    for i in list1:
        if(i > 100):
            list2.append(i)
        else:
            continue
    return list2
################################################
################################################
################################################
with open("log.txt", "a+") as file:
    file.write("User logged in\n")
    file.seek(0)
    print(file.read())

################################################
################################################
################################################
def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]
    except KeyError:
        return "Student not found in the system"
################################################
################################################
################################################
valid_sales = []

with open("sales.txt", "r") as file:
    for line in file:
        try:
            number = int(line.strip())
            valid_sales.append(number)
        except ValueError:
            pass  # Skip invalid lines

total_sales = sum(valid_sales)
print("Total sales:", total_sales)
###############################################
###############################################
###############################################
def fizzBuzz(n):
    answer = []
    for i in range(1, n + 1):
        word = ""
        if i % 3 == 0:
            word += "Fizz"
        if i % 5 == 0:
            word += "Buzz"
        answer.append(word or str(i))
    return answer
###############################################
###############################################
###############################################
def moveZeroes(nums):
    insert_pos = 0
    
    # Move all non-zero elements to the front
    for num in nums:
        if num != 0:
            nums[insert_pos] = num
            insert_pos += 1
            
    # Fill the remaining positions with zeroes
    while insert_pos < len(nums):
        nums[insert_pos] = 0
        insert_pos += 1
###############################################
###############################################
###############################################
def twoSum(nums, target):
    seen = {}  # Stores {number: index}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
###############################################
###############################################
###############################################
def isPalindrome(x):
    s = str(x)
    return s == s[::-1]
###############################################
###############################################
###############################################
def mySqrt(x):
    if x < 2:
        return x

    left, right = 1, x // 2

    while left <= right:
        mid = (left + right) // 2
        square = mid * mid

        if square == x:
            return mid
        elif square < x:
            left = mid + 1
        else:
            right = mid - 1

    return right
###############################################
###############################################
###############################################
total = 0

with open("numbers.txt", "r") as file:
    for line in file:
        try:
            num = int(line.strip())
            total += num
        except ValueError:
            pass  # Ignore invalid lines

print(f"Sum = {total}")
#################################################
#################################################
#################################################
try:
    with open("message.txt", "r") as file:
        content = file.read()
        print(content.upper())
except FileNotFoundError:
    print("Error: message.txt was not found.")
#################################################
#################################################
#################################################
scores = {"John": 85, "Sara": 92, "Fraol": 78}

name = input("Enter a student name: ")

try:
    print(scores[name])
except KeyError:
    print("Student not found!")
#################################################
#################################################
#################################################
sentence = input("Enter a sentence: ")
words = sentence.split()

word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)
#################################################
#################################################
#################################################
grades = {"John": "A", "Sara": "B", "Musa": "A"}

inverted = {}
for student, grade in grades.items():
    if grade not in inverted:
        inverted[grade] = []
    inverted[grade].append(student)

print(inverted)




