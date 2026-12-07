# que=1

# numbers=[10, 20, 30, 40,50]
# print(numbers[0])
# print(numbers[-1])

# que=2

# names=["ali", "ahmed", "umer", "bilal","sami"]
# names[1]="alice"
# print(names)

# que=3

# list=[10, 20, 30, 40, 50]
# for i in list:
#     print(i)

# que=4

# numbers=[10, 20, 30, 40, 50]
# numbers.append(60)
# numbers.insert(1,15)
# numbers.extend([70, 80])
# print(numbers)

# que=5

# number =[10, 20, 30, 20, 50, 60]
# number.remove(20)
# number.pop()
# print(number)
# number.pop(2)
# print(number)

# que=6


# numbers=[10, 20, 30, 40, 50]
# print(20 in numbers)

# que=7

# numbers=[10, 20, 30, 40, 50]
# print(len(numbers))

# que=8
# numbers=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# print(numbers[0:5])

# que=9
# numbers=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# print(numbers[: :2])

# que=10

# numbers=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# newlist=numbers[::-1]
# print(newlist)
# print(numbers)

# que=11
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# print(matrix[1][1])

# que=12

# matrix = [
#     [1,2],
#     [3,4]
# ]

# for row in matrix:
#     for col in row:
#         print(col, end=" ")
#     print()

# que=13
# matrix = [
#     [1,2],
#     [3,4]
# ]

# for row in range(len(matrix)):
#     add=0
#     for col in range(len(matrix[0])):
#         add += matrix[row][col]
        
#     print(add)

# que=14
# matrix = [
#     [1,2],
#     [3,4]
# ]
# add=0
# for row in range(len(matrix)):
  
#     for col in range(len(matrix[0])):
#         add += matrix[row][col] 
# print(add)    

# row=int(input("Enter the no .of rows:"))
# col=int(input("Enter the no .of col:"))

# matrix=[]
# for i in range(row):
#     lst=[]
#     for j in range(col):
#         element=int(input(f"enter element at {i,j} :"))
#         lst.append(element)
#     matrix.append(lst)

# for i in range(row):
#     for j in range(col):
#         print(matrix[i][j],end=" ")
#     print()    