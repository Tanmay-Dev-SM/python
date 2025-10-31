#Basics Loops (For, While)

#While Loop
#Repeat a block while a condition is True
i = 0
while i < 3:
    print(i)
    i += 1
#Can include an else block (if loop ends normally)
#Will be executed after the loop work finishes
else:
    print("This will print after the loop ends")

#For Loop
#Iterate over sequences like lists, tuples, string or ranges
for x in [1, 2, 3]:
    print(x)
#Iterate with Range
for i in range(6):
    print(i)
#Iterage with Range parameters
for i in range(1, 6, 2):
    print(i)

#Nested Loops
for i in range(2):
    for j in range(3):
        print(i, j) #Total iteration will be equal to outer * inner (inner first than outer second)

#Break and Continue
for i in range(10):
    if i == 5:
        break # exits the neareast loop immediately
    print(i)

for i in range(5):
    if i == 2:
        continue # skips to next iteration
    print(i)

#Pass a placeholder when no code is needed yet
for i in range(3):
    pass # does nothing

#Enumeration and iterating dictionaries

#Looping with index
for index, value in enumerate(["a", "b", "c"]):
    print(index, value)

#Looping through dic
for key, value in {"a" : 1, "b" : 2}.items():
    print(key, value)

#For else loop with break
#When the iteration is complete and than it goes to else block 
successful = False

for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else:
    print("Attempted 3 times and failed")
