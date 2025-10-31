# input() = A function that prompts the user to enter data
#           Returns the entered data as a string

#name = input("What is your Name ?: ")
# age = int(input("How old are you ?: ")) # we have to convert the type as it return as string and we need int for arithmetic operators

# age += 1

# print(f"Hello {name}!")
# print("Happy Birthday")
# print(f"Your age is {age}!")

# Some notes for User input are 

# Basic Functioning 
#input() pauses the program until the user types something and presses Enter.
#The return value is always a string (str type), even if you type numbers.

# Typecasting User Input
# age = int(input("Enter your age: "))
# height = float(input("Enter your height: "))

# Taking Multiple Inputs in One Line
name, city = input("Enter name and city: ").split()
print(name, city)
#split() → breaks input string into list using spaces (default)

# Taking Multiple Input for Integers in One Line
a, b, c = map(int, input("Enter 3 numbers: ").split())
print(a, b, c)
#split() → breaks input string into list using spaces (default).
#map() → applies a function (like int) to each element.

# Changing Split Separator
a, b = map(int, input("Enter two numbers separated by comma: ").split(','))
print(a, b)

# Taking List Input
numbers = list(map(int, input("Enter numbers: ").split()))

print(numbers)

# There are other forms of input validiton see chatgpt response for that


