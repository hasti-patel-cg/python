# que=1
# dic={"name":"Asha",
#      "age":19}
# print(dic)

# que=2
# dic={"name": "Ravi", "city": "Pune"}
# print(dic["city"])

# que=3
# dic={"item": "pen", "price": 10}
# dic["price"]=15
# print(dic)

# que=4
# dic={"name":"Mina"}
# dic["course"]="Python"
# print(dic)

# que=5
# dic={"red": "#f00", "green": "#0f0", "blue": "#00f"}
# dic.pop("green")
# print(dic)

# que=6

# dic={"Math": 90, "Science": 85, "English": 88}
# for key,value in dic.items():
#     print(key,value)


# que=7

# dic={"name": "Arun", "age": 20}
# print(dic.get("city","Unknown"))

# que=8
# dic={"book": 120, "pen": 15, "bag": 500}
# j=0
# for i in dic.values():
#     j+=i
# print(j)
    
# que=9    

# dic1={"a": 1, "b": 2}
# dic2={"b": 5, "c": 3}
# dic1.update(dic2)
# print(dic1)


# que=10


# que=11

# dic={"Asha": 82, "Ravi": 95, "Mina": 88}

    
# que=12
# dic={"Asha": {"Math": 90, "Science": 85}, "Ravi": {"Math": 78, "Science": 92}}

# print(dic["Ravi"]["Science"])


# que=13

dic={"Asha": 101, "Ravi": 102, "Mina": 103}
dic1={}
for i,j in dic.items():
    print((f"{j} : {i}"))




#     print(dic1,end=" ")
# que=14



# que=15
# student={"Sales": ["Asha", "Ravi"], "Tech": ["Mina", "Ravi"]}

# output={}
# for key,value in student.items():
#     for name in value:
#         if name not in output:
#             output[name]=[]
#         output[name].append(key)

# for key,value in sorted(output.items()):
#     print(f"{key}:{",".join(value)}")            



















# word = "superman"

# letters = list(word)

# for i in range(len(letters)):
#     for j in range(i + 1, len(letters)):
#         if letters[i] > letters[j]:
#             letters[i], letters[j] = letters[j], letters[i]

# result = "".join(letters)

# print(result)













