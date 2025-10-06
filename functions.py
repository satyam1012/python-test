# functions in python
# 1)user define

# a) function without parameter and without return

# def add():
#     a=int(input("enter a"))
#     b=int(input("enter b"))
#     print(a+b)
# add()

# def sqrt():
#     n=int(input("enter n ="))
#     print(n**0.5)
# sqrt()

# b) fuction with parameter and without return
     
# def add1(a,b):
#     c=a+b
#     print(c)
# add1(7,8)

# n=int(input("n---"))
# m=int(input("m---"))
# add1(n,m)

# def sqt(n):
#     print(n**0.5)
    
# sqt(10)

# n=int(input("enter n"))
# def sqt(n):
#     print(n**0.5)

# sqt(n)

# MULTIPLICATION

# def add1(a,b):
#     c=a*b
#     print(c)
# add1(7,8)

# c)fuction without parameter and with return

# def add2():
#     a=int(input("enter a"))
#     b=(int(input("enter b")))
#     c=a+b
#     return f"sum of {a}+{b}={c}"
# print(add2())

# d) function with parameter and with return

# def add2(a,b):
#     c=a+b
#     return f"sum of {a}+{b}={c}"
# print(add2(10,12))

# a=int(input("enter a"))
# b=(int(input("enter b")))
# print(add2())

# 1) local variable = it works into the function's scope

# def func():
#     n1=100
#     print(n1)
#     print(n1+900)
# func()
# print(n1)


# 2) global variable = it works everywhere ( we can access it everywhere)

# def func():
#     global n3
#     n3=100
#     print(n3)
#     print(n3+900)
# func()
# print(n3)

# for solving mathmatical equations
# a=1
# b=6
# c=9
# d=b**2-4*a*c
# val1=(-b+(d**0.5))/2*a
# print(val1)

# recursion = it is concept where fuction runs repeatedly in it
# factorial numbers using the recursion in function
# def fact(n):
#     if n<=1:
#         return 1
#     else:
#         return n*fact(n-1)

# print(fact(5))
     

# fibonacci series using recursion (fibonacci: last number+1= fibonacci of 1[0+1=1,+1])
def fib(n):
#     if n<=1:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)

# n=int(input("enter"))
# for i in range(n):
#     print(fib(i),end=" ")

# Armestrong number (a number that equals the sum of its own digits, each raised to the power of the total number of digits in the number)

# n=input("enter number to check armestrong number")
# val=0
# for i in n:
#     val=val+int(i)**len(n)   # main logic is here
# print(val)

# if int(n)==val:
#     print("this is armestrong number")
# else:
#     print("this is not armestrong number")


# palindrom checking

# def per(a):
#   if a.lower()==a[::-1].lower():
#       print(f"{a} is palindrome ")
#   else:
#       print("not")
# per("madam")

# palindrome checking by taking input from user

# st=input("enter word")
# per(st)

