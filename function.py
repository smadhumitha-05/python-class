# def myfunc():
#     print("I am Madhumitha")
# myfunc()

# # Arguments and parameter
# x=int(input("enter the first value:"))
# y=int(input("enter the second value:"))
# def sub(a,b):
#     print(a-b)
# sub(x,y)  
# scope in python
# 1 local scope
# def greet():
#     x=10
#     print(x)
# greet()

# # 2 global scope 
# x=10
# def my_func():
#     print(x)
# my_func()

# #3 enclosing scope
# def outer():
#     x=10
#     def inner():
#         print(x)
#     inner()
# outer()

# 4 built in scope
# name="madhu"
# print(len(name))

# return function
# ex:1
# name="madhu"
# def my_func():
#     print("my name is madhu")
#     return "I am madhu"
# print(my_func()) 
# ex:2
# def square(n):
#     return n*n
# value=square(5)
# print(value)
# ex:3
# def name():
#     return "madhu"
# name2=name()
# print(name2)
# ex:4 
# a=int(input("enter a:"))
# b=int(input("enter b:"))
# def multiple(a,b):
#     return a*b
# print(multiple(a,b))

# default params
# def numbers(a,b,c=0):
#     print(a,b,c)
# numbers(10,20)

# def add(a,b=10):
#     print(a+b)
# add(5)
# add(5,25)


# Arbitary arguments
# types
# 1) *args positional arguments
# def add(*numbers):
#     print(sum(numbers))
# add(10,20)
# add(10,20,30,40)

# def students(*names):
#     print(names)
# students("madhu","narmadha")

# 2) **kwargs
# def students(**details):
#     for key,values in details.items():
#         print(key,":",values)
# students(name="madhu",age=20,city="tindivanam")

# def students(**details):
#     print(details)
# students(name="madhu",age=20,city="tindivanam")

# Anonymous function
# square
# square=lambda x:x*x
# print(square(5))
# # addition
# add=lambda a,b:a+b
# print(add(10,20))


