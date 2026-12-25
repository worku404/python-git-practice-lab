number = int(input("Enter number"));
array = []
for i in range(1,number+1):
    if(i%3 == 0 and i%5 ==0):
        array.append("FizzBuzz")
    elif (i%3 ==0 and i%5!=0):
        array.append("Fizz")
    elif(i%5 ==0 and i%3!=0):
        array.append("Buzz")
    else:
        array.append(str(i))

print(array)