# 2D collection in Python

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# print(matrix[0])#row 1
# print(matrix[1])#row 2
# print(matrix[2])#row 3

# print(matrix[0][0])#1st column
# print(matrix[1][0])#2nd column
# print(matrix[2][0])#3rd column

#using loops

#Getting all the rows
for i in matrix:
    print(f"Rows are {i}")

#Getting all the columns
for i in range(len(matrix[0])):
    col = [row[i] for row in matrix]
    print(f"Cols are {col}")

# len(matrix[0]) will give 3 so i -> 0, 1, 2
# i = 0
#col = [row[0] for row in matrix] -> [1, 2, 3] -> row[0] - 1
#col = [row[0] for row in matrix] -> [4, 5, 6] -> row[0] - 4
#col = [row[0] for row in matrix] -> [7, 8, 9] -> row[0] - 7
# i = 1
#col = [row[1] for row in matrix] -> [1, 2, 3] -> row[1] - 2
#col = [row[1] for row in matrix] -> [4, 5, 6] -> row[1] - 5
#col = [row[1] for row in matrix] -> [7, 8, 9] -> row[1] - 8
# i = 2
#col = [row[2] for row in matrix] -> [1, 2, 3] -> row[2] - 3
#col = [row[2] for row in matrix] -> [4, 5, 6] -> row[2] - 6
#col = [row[2] for row in matrix] -> [7, 8, 9] -> row[2] - 9

#Dynamic creation 
rows = int(input("Enter Rows "))
cols = int(input("Enter Cols "))

matrix = [[0 for _ in range(cols)] for _ in range(rows)]
print(matrix)

#Length
print(len(matrix))       # rows → 3
print(len(matrix[0]))    # columns → 4



