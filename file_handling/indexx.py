# import csv

# with open('file_handling/students.csv', 'w', encoding='utf-8', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['name', 'marks'])
#     writer.writerows([['Ravi', 80], ['Neha', 90],['dhruvi',89]])


# with open('file_handling/students.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# with open('file_handling/students.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["name"],row["marks"])

# total=0
# count=0
# with open('file_handling/students.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         total+=int(row["marks"])
#         count+=1
#         avg=total/count
#         if int(row["marks"])>80:
#             name=row["name"]
#             print(name)       
# print("total :",total)
# print("avg :",avg)    


# import json

# with open('file_handling/student.json', 'r', encoding='utf-8') as file:
#     student = json.load(file)
#     # print(student)

# print(student["name"])
# print(student["marks"][0])
# print(student["passed"])


