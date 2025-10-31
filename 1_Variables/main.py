# variable = A container for a value (string, integer, float, boolean, etc.)
# A variable behaves as if it was the value it contains

# Basic Variable Declarations

x = 10          #integer
name = "Tom"    #string
pi = 3.14       #float

# No explicit declartion needed
# Type is determined at runtime and it can change during runtime (dynamic typing)
# !!!Everything in Python is an "object" (even numbers, functions, classes)

# Dynamic Typing
x = "Hello" # earlier int now it is string

# Name just points to a new object in memory, Old objects may be garbage collected if unreferenced

# Multiple Assignments
a, b, c = 1, 2, 3
x = y = z = 5 # all point to same object 5

# Type Checking using type() or isinstance()
x = 3.5
print(type(x))
print(isinstance(x, float))

# Objet Identity and Reference 
# Each object has an identity (address in Memory)
# id() keyword gives the memory address
x = 5
y = x
print(id(x), id(y)) # same id, both refer to same object

# Mutable Vs Immutable
# Immutable objects (int, str, tuple) create new objects when changed.
# Mutable objects (list, dict, set) can change in place.

# example of this concept
x = 5
x = 6 # creates a new object

a = [1, 2]
b = a
b.append(3)
print(a) # [1, 2, 3] -> both refer to same object means "a" is also changed and "b" is also changes

# Constance (by convention) it has no real constants, but uppercase names are treated as such
PI = 3.14
MAX_SPEED = 120

# Variable Lifetime
# Local variables exist while the function runs.
# Global variables persist for the lifetime of the program.

# Naming convention for Variables
# Use descriptive names (user_count, not uc).
# Follow snake_case.
# Keep constants uppercase.
# Avoid reusing built-in names (list, sum, id).

# -------------------------------
# Python Built-in Data Types
# -------------------------------

# Numeric Types
# int        → Immutable Whole numbers (e.g., 5, -100)
# float      → Immutable Numbers with a decimal point (e.g., 3.14, -0.5)
# complex    → Immutable Complex numbers (e.g., 1 + 2j)

# Text Type
# str        → Immutable Sequences of characters, enclosed in single or double quotes (e.g., "hello", 'Python')

# Sequence Types
# list       → Mutable Ordered, mutable collections of items, enclosed in square brackets   (e.g., [1, 2, 3], ["apple", "banana"])
# tuple      → Immutable Ordered, immutable collections of items, enclosed in parentheses (e.g., (1, 2, 3), ("red", "green"))
# range      → Immutable Represents an immutable sequence of numbers, often used in loops (e.g., range(5))

# Mapping Type
# dict       → Mutable Unordered collections of key-value pairs, enclosed in curly braces   (e.g., {"name": "Alice", "age": 30})

# Set Types
# set        → Mutable Unordered collections of unique items, enclosed in curly braces   (e.g., {1, 2, 3}, {"a", "b", "c"})
# frozenset  → Immutable (immutable version of set)

# Boolean Type
# bool       → Immutable Represents truth values, (True or False)

# Binary Types
# bytes      → Immutable Immutable sequences of bytes. (immutable sequence of bytes)
# bytearray  → Mutable Mutable sequences of bytes.   (mutable sequence of bytes)
# memoryview → Mutable A memory view object.   (provides a view over memory buffer)

# None Type
# NoneType   → Immutable Represents the absence of a value, with the single value None (represents no value; only value is None)




