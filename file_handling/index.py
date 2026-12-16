# que=1

# file = open("file_handling/students.txt", "w", encoding="utf-8")
# print(file.write("Rahul"))
# file.close()


# que=2

# file = open("file_handling/message.txt", "r", encoding="utf-8")
# print(file.read())
# file.close()

# que=3

# file = open("file_handling/subjects.txt", "r", encoding="utf-8")
# print(file.readline(),end="")
# print(file.readline(),end="")
# file.close()

# que=4
# file = open("file_handling/colors.txt", "r", encoding="utf-8")
# print(file.readlines())
# file.close()

# que=5

# file = open("file_handling/students.txt", "a", encoding="utf-8")
# file.write("\nAmit")
# file.close()

# que=6
# file = open("file_handling/notes.txt", "r", encoding="utf-8")
# count=0
# for i in file:
#     count+=1
# print(count)    
# file.close()

# que=7

# file = open("file_handling/story.txt", "r", encoding="utf-8")
# count=0
# for i in file:
#     for j in i.split():
#         count+=1
# print(count)        
# file.close()

# que=8
# file = open("file_handling/marks.txt", "r", encoding="utf-8")
# total=0
# for i in file:
#     total +=int(i)
#     avg=total/3
# print("total :",total)
# print("Average :",avg)  
# file.close()  
    
# que=9    

# with open("file_handling/source.txt", "r", encoding="utf-8") as file:
#     print(file.readlines())
# with open("file_handling/destination.txt", "w", encoding="utf-8") as file:
#     file.writelines(['Learning Python\n', '\n', 'File handling is useful'])
      
# que=11

# with open("file_handling/numbers.txt", "r", encoding="utf-8") as file:
#     for i in file:
#         num = int(i.strip())

#         if num % 2 == 0:
#             print(num)

#             with open("file_handling/even.txt", "a", encoding="utf-8") as f:
#                 f.write(str(num) + "\n")

#         else:
#             with open("file_handling/odd.txt", "a", encoding="utf-8") as f:
#                 f.write(str(num) + "\n") 

# que=12

# with open("file_handling/raw.txt", "r", encoding="utf-8") as file:
#     line= file.readlines()
# with open("file_handling/clean.txt", "w", encoding="utf-8") as file:

#     for lines in line:
#         if lines.strip():
#            file.write(lines)
            

# que=13



# que=14
 
# with open("file_handling/marks1.txt", "r", encoding="utf-8") as file:
#     line= file.readlines()
     
# with open("file_handling/result.txt", "w", encoding="utf-8") as file:
#     for i in line:
#         if i:
#             name,marks=i.split()

#             if int(marks)>=40:
#                 file.write(name+" pass\n")
#             else:
#                 file.write(name+" Fail\n")


# que=15

  
