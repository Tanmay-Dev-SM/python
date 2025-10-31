# Typecasting is the process of converting a from one data type to another 

# There are two types of casting 
# Implicit (automatic)
# Explicit (manual)

# Implicit Casting (coverts "smaller data type" to "larger compatible type" during operations)
a = 5       # int
b = 2.5     # float
c = a + b   # int + float → float
print(c)    # 7.5
print(type(c))  # <class 'float'>

# Explicit Casting is vice versa of Implicit we have to tell and it also result in loss of data

# Below are some examples of this
# Numeric to string
a = 10
b = str(a)
print(b, type(b))  # '10' <class 'str'>

# String to int
s = "25"
n = int(s)
print(n + 5)  # 30

# Float to int
x = 5.99
print(int(x))  # 5  (fraction truncated)

# List to tuple
l = [1, 2, 3]
t = tuple(l)
print(t)  # (1, 2, 3)

#Rules and Notes:
#Loss of Data Possible: float → int truncates decimals.
#Invalid Conversions Raise Errors:
#int("abc")  # ValueError
#Booleans: bool(0) and bool("") → False; everything else → True.
#String Conversion: only works if the string represents a valid literal for that type.


