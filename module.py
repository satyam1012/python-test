def per(a):
  if a.lower()==a[::-1].lower():
      print(f"{a} is palindrome ")
  else:
      print("not")

# def fib(n):
#     if n<=1:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)

# n=int(input("enter"))
# for i in range(n):
#     print(fib(i),end=" ")


def fact(n):
    if n<=1:
        return 1
    else:
        return n*fact(n-1)
