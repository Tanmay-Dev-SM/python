#indexing = accessing elements of a sequence using [] (index operator)
#           [start : end : step]
# note 
# "start" parameter is inclusive so we have specify the correct index !!by defualt it is zero
# "end" parameter is exclusive so if we said 4 than it count to 3 that is 1 less

credit_number = "1234-5678-9012-3456"

# print(credit_number[0])
# print(credit_number[1])
# print(credit_number[2])
# print(credit_number[3])

# #print(credit_number[0 : 4]) # getting the first 4 digits
# print(credit_number[:4]) # same result we omit the start index
# print(credit_number[5:9])
# print(credit_number[5:]) # get all the number after starting index 

# negative index
print(credit_number[-4:])
print(credit_number[::-1]) # !!! This is used for reversing the string 

