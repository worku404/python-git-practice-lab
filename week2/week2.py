from pathlib import Path


WEEK2_FOLDER = Path(__file__).parent


# Question 1
def get_discount_message(items):
    if items > 3:
        return "Discount applied"
    return "No discount"


# Question 2
def get_expensive_products(prices):
    return [price for price in prices if price > 100]


# Question 3
def log_user_activity():
    log_file = WEEK2_FOLDER / "log.txt"

    with log_file.open("a", encoding="utf-8") as file:
        file.write("User logged in\n")

    with log_file.open("r", encoding="utf-8") as file:
        print(file.read(), end="")


# Question 4
def get_grade(student_grades, student_name):
    try:
        return student_grades[student_name]
    except KeyError:
        return "Student not found in the system"


# Question 5
def read_sales_file():
    sales_file = WEEK2_FOLDER / "sales.txt"

    with sales_file.open("r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())


# Question 6
def calculate_total_sales():
    sales_file = WEEK2_FOLDER / "sales.txt"
    valid_sales = []

    with sales_file.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                valid_sales.append(int(line.strip()))
            except ValueError:
                continue

    return sum(valid_sales)


# Question 7
def fizz_buzz(n):
    answer = []

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            answer.append("FizzBuzz")
        elif i % 3 == 0:
            answer.append("Fizz")
        elif i % 5 == 0:
            answer.append("Buzz")
        else:
            answer.append(str(i))

    return answer


# Question 8
def move_zeroes(nums):
    insert_position = 0

    for number in nums:
        if number != 0:
            nums[insert_position] = number
            insert_position += 1

    for index in range(insert_position, len(nums)):
        nums[index] = 0


# Question 9
def two_sum(nums, target):
    seen = {}

    for index, number in enumerate(nums):
        difference = target - number
        if difference in seen:
            return [seen[difference], index]
        seen[number] = index

    return []


# Question 10
def is_palindrome(x):
    if x < 0:
        return False

    original = x
    reversed_number = 0

    while x > 0:
        reversed_number = reversed_number * 10 + x % 10
        x //= 10

    return original == reversed_number


# Question 11
def integer_square_root(x):
    if x < 2:
        return x

    low = 1
    high = x // 2

    while low <= high:
        middle = (low + high) // 2
        square = middle * middle

        if square == x:
            return middle
        if square < x:
            low = middle + 1
        else:
            high = middle - 1

    return high


# Question 12
def sum_valid_numbers():
    numbers_file = WEEK2_FOLDER / "numbers.txt"
    total = 0

    with numbers_file.open("r", encoding="utf-8") as file:
        for line in file:
            try:
                total += int(line.strip())
            except ValueError:
                continue

    return total


# Question 13
def read_file_uppercase():
    message_file = WEEK2_FOLDER / "message.txt"

    try:
        with message_file.open("r", encoding="utf-8") as file:
            print(file.read().upper(), end="")
    except FileNotFoundError:
        print("File not found!")


# Question 14
def get_student_score(scores, student_name):
    try:
        return scores[student_name]
    except KeyError:
        return "Student not found!"


# Question 15
def count_word_frequency(sentence):
    word_frequency = {}

    for word in sentence.split():
        word_frequency[word] = word_frequency.get(word, 0) + 1

    return word_frequency


# Question 16
def invert_dictionary(grades):
    inverted = {}

    for name, grade in grades.items():
        inverted.setdefault(grade, []).append(name)

    return inverted


def main():
    # Question 1
    items = int(input("Enter the number of items: "))
    print(get_discount_message(items))

    # Question 2
    prices = [120, 45, 300, 85, 150]
    print(get_expensive_products(prices))

    # Question 3
    log_user_activity()

    # Question 4
    grades = {"John": 85, "Sara": 92}
    print(get_grade(grades, "John"))
    print(get_grade(grades, "Mark"))

    # Question 5
    read_sales_file()

    # Question 6
    print(calculate_total_sales())

    # Question 7
    print(fizz_buzz(5))

    # Question 8
    nums = [0, 1, 0, 3, 12]
    move_zeroes(nums)
    print(nums)

    # Question 9
    print(two_sum([2, 7, 11, 15], 9))

    # Question 10
    print(is_palindrome(121))

    # Question 11
    print(integer_square_root(8))

    # Question 12
    print(f"Sum = {sum_valid_numbers()}")

    # Question 13
    read_file_uppercase()

    # Question 14
    scores = {"John": 85, "Sara": 92, "Fraol": 78}
    student_name = input("Enter a student name: ")
    print(get_student_score(scores, student_name))

    # Question 15
    sentence = input("Enter a sentence: ")
    print(count_word_frequency(sentence))

    # Question 16
    student_grades = {"John": "A", "Sara": "B", "Musa": "A"}
    print(invert_dictionary(student_grades))


if __name__ == "__main__":
    main()
