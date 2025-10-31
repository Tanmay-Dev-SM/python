# Escape Sequences in Strings
print("Hello\nWorld")  # Newline
print("Hello\tWorld")  # Tab
print("He said, \"Hello!\"")  # Double quote
print('It\'s a beautiful day!')  # Single quote
print("C:\\Users\\Name")  # Backslash
print("First Line\rSecond Line")  # Carriage return
print("Column1\bColumn2")  # Backspace
print("Unicode: \u03A9")  # Unicode character (Omega symbol)
print("Hex: \x48\x65\x6C\x6C\x6F")  # Hexadecimal representation of "Hello"
print("Octal: \110\145\154\154\157")  # Octal representation of "Hello"
print("Raw String: r\"C:\\path\\to\\file\"")  # Raw string
print(r"Raw String: C:\path\to\file")  # Raw string without escape processing




# Here are some of most important built in string methods

#Case Conversion
s = "hello World"
print(s.upper())       # "HELLO WORLD" to uppercase
print(s.lower())       # "hello world" to lowercase
print(s.title())       # "Hello World" every first letter
print(s.capitalize())  # "Hello world" only first letter
print(s.swapcase())    # "HELLO wORLD" swap the case 

# Searching zero based indexing
s = "programming in python"
print(s.find("python"))     # 15 first charcter from left side
print(s.rfind("in"))        # 17 first character from right side
print(s.startswith("pro"))  # True Checks if a string begins with the given substring.
print(s.endswith("on"))     # True Checks if a string ends with the given substring.

# Replacing and Stripping
s = "  apple, banana, cherry  "
s.strip()               # removes spaces from both ends  
s.replace("banana","grape")  # replaces 'banana' with 'grape'  
s.removeprefix("  ")    # removes given prefix if present  
s.removesuffix("  ")    # removes given suffix if present  


# Splitting and Joining
s = "one,two,three"
s.split(",")            # splits string into list by ','  
s.rsplit(",",1)         # splits from right only once  
s.splitlines()          # splits by newline characters  
"-".join(['a','b','c']) # joins list into string with '-' between  


# Checking Contents
s = "Python3"
print(s.isalpha())      # False
print(s.isalnum())      # True
print(s.isdigit())      # False
print(s.islower())      # False
print(s.isupper())      # False
print("   ".isspace())  # True
print("Hello".istitle())# True
print("var_name".isidentifier())  # True

# Counting and Partitioning
s = "banana"
s.count("a")            # counts how many 'a' in string  
s.partition("na")       # splits into 3 parts at first 'na'  
s.rpartition("na")      # splits into 3 parts at last 'na'  


# Formatting
name = "Alice"
age = 25
print("Name: {}, Age: {}".format(name, age)) # inserts variables into placeholders  
print(f"Name: {name}, Age: {age}")   # f-string modern form 

table = str.maketrans("aeiou", "12345")  # creates character mapping  
print("education".translate(table))  # "2d5c1t34n"  replaces letters using that mapping  

# Encoding
s = "hello"
encoded = s.encode('utf-8')
print(encoded)               # b'hello'  # converts text to bytes  
print(encoded.decode())      # "hello" # converts bytes back to text  
