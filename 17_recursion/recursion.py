# section A


# # que 1
# def show(n):
#     if n == 0:
#         print("Stop")
#         return
#     print(n)
#     show(n - 1)
#     print(n)
# show(2)
# output =  2
#           1
#         Stop
#           1
#          2
         

# # que 2
# def total(n):
#     if n == 0:
#         return 0
#     return n + total(n - 1)
# base-case = if n==0:
#              return 0

# # que 3
# def count(n):
#     if n == 0:
#         return
#     count(n + 1)
# bug = we are not calling the function.

# # que 4
# def answer(n):
#     if n == 0:
#         return 0
#     n + answer(n - 1)
# print(answer(3))
# on 36th line return i will write

# # que 5
# def countdown(n):
#     if n ==0:
#         return "Done!"
#     print(n)
#     return countdown(n-1)
# print(countdown(3))


# que 6

# def fun(n):
#     if n == 0:
#         return 
#     fun(n - 1)
#     print(n)

# fun(4)   

# que 7

# def sum_of_to(n):
#     if n == 0:
#         return 0
#     return n + sum_of_to(n - 1)


# print(sum_of_to(5))
# print(sum_of_to(0))

# que=8

# def factorial(n):
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)

# print(factorial(4))
# print(factorial(0))

# que=9

# def digit_sum(n):
#     if n == 0:
#         return 0
#     return n % 10 + digit_sum(n // 10)

# print(digit_sum(583))
# print(digit_sum(0))
# print(digit_sum(7))

# que=10

# def power(a, b):
#     if b == 0:
#         return 1
#     return a * power(a, b - 1)

# print(power(2, 5))  
# print(power(9, 0))  
# print(power(3, 1))  

 
# count=0
# def fun(n,count):
#     if n==count:
#         return
#     count+=1
#     print(count)
#     fun(n,count)

# fun(4,count)

# que=11
# def count_digits(n):
#     if n == 0:
#         return 0
#     return 1 + count_digits(n // 10)
    
# print(count_digits(5382))


# secotion c

# que=12

# def reverse_text(s):
#     if len(s) == 0:
#         return ""
#     return s[-1] + reverse_text(s[:-1])
      
# print(reverse_text("cat"))  
# print(reverse_text("a"))   
# print(reverse_text(""))  

# que=13

# def fibonacci(n):
#     if n <= 1:
#         return n
#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(0))  # 0
# print(fibonacci(1))  # 1
# print(fibonacci(6))  # 8


# que=15

# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)

# print(mystery(0))  # 0
# print(mystery(1))  # 1
# print(mystery(2))  # 1

# que=16


# def factorial(n):
#     if n == 0:
#         return 0

#     return n * factorial(n - 1)

# que=17

# def stop_at_zero(n):
#     if n == 0:
#         return

#     return stop_at_zero(n - 1)

# import math as m
# from math import *

# # print(m.ceil(4.1))
# # print(m.floor(4.9))

# print(ceil(4.1))
# print(floor(4.9))

# import statistics

# marks = [70, 80, 90, 100]

# print(statistics.mean(marks))
# print(statistics.median(marks))

# import datetime

# today = datetime.date.today()

# print(today)

# import datetime

# current_time = datetime.now().year

# print(current_time)