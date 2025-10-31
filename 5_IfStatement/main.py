# IF Statement are used for conditional execution it lets our code decide which block to run based on whether a condition is TRUE or FALSE

# Basic Syntax
# if condition:
#     statement(s)

# The condition is any expression that evaluates to True or False.

# Indentation is mandatory in Python (usually 4 spaces).

# if-else Block
age = 18
if age >= 18:
    print("Adult")
else:
    print("Minor")

# if-elif-else ladder allows for checking multiple condition in order
marks = 75
if marks >= 90:
    print("A grade")
elif marks >= 75:
    print("B grade")
elif marks >= 60:
    print("C grade")
else:
    print("Fail")

# nested if 
x = 10
if x > 0:
    if x % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")

# Short Hand if
x = 5
if x > 0: print("Positive")

# Short Hand if-else using Ternry Operator
print("Even") if x % 2 == 0 else print("Odd")

# Membership and Identiy Test 
# in not in 
# is is not
if "a" in "apple":
    print("Found")

#if x is y:
    print("Same object")

# Boolean Context
#Any non-zero number, non-empty string/list, or True value counts as True.
#0, None, False, and empty containers count as False.
if []:
    print("True")
else:
    print("False")  # Runs because empty list is False

# !!! Python does not use {} braces for code blocks.
# Instead, it uses indentation (spaces or tabs) to define the block scope.
if x > 5:
    print("x is greater than 5")
    print("This is another statement")

# The colon (:) starts the block.
# All indented lines after it belong to that block.
# When indentation ends, the block ends.

# Indentation Rules:
#  Standard indentation: 4 spaces per level (preferred, not tabs).
#  Mixing tabs and spaces can cause IndentationError.

# if condition:
#     statement1
#     statement2
# statement3  # outside the block



