# # for i in range(1,10):
# #     print(i)

# # for i in range(1,11):
# #     print(i)

# # for i in range(1,11):
# #     print(2*i)

# # for i in range(2,22,2):
# #     print(i)

# # for i in range(1,11):
# #     print(f"2*{i}={i*2}")

# # for i in range(2,22,2):
# #     print(f"2*{i}={i*2}")

# # for i in range(4,41,4):
# #     print(i)

# # for i in range(50,0,-5):
# #     print(i)           # it prints reverse from 50 to 0 with 5 difference

# # n=int(input("enter n"))
# # for i in range(10,0,-1):
# #     print(n*i)         # it prints reverse of 2th table

# # n=int(input("enter n"))
# # for i in range(1,11):
# #     print(f"{n*i}={n*i}")  

# lst=[1,2,3,4,5,6,7,8,9,10]
# for i in lst:
#     print(i)

# print(len(lst))

# for i in range(len(lst)):
#     print(i)

# # for showing lists values with else part
# for i in range(len(lst)):
#     print(lst[i])
# else:
#     print("stop")

# # for even numbers

# for i in lst:
#     if i%2==0:
#         print(i)

# # for odd numbers
# for i in lst:
#     if i%2==1:
#         print(i)

# # for printing differently

# for i in lst:

#  if i%2==0:
#     print(f"{i} is even number")
#  else:
#     print(f"{i} is odd number")


# ev_lst=[]
# odd_lst=[]
# for i in lst:
#     if i%2==0:
#         ev_lst.append(i)
#     else:
#         odd_lst.append(i)

# print(f"EVEN_LIST{ev_lst}")
# print(F"ODD_LIST{odd_lst}")


# age=[23,24,36,20]
# name=["om","ravi","rahul","pooja","rohan","shiva"]
# dict(zip(age,name))
# print(dict(zip(age,name)))

# a=zip(age,name)
# print(max(a))

# # find and printing the name which not start with r letter
# name=["om","ravi","rahul","pooja","rohan","shiva"]
# for i in range(len(name)):
#  if name[i][0]!="r":
#     print(name[i])

# printing a addition of some numbers using loop
# sum=0
# for i in range(1,101):
#   sum=sum+i
# print(sum)

# # factorial number
# fact=1
# for i in range(1,10):
#    fact=fact*i
# print(fact)

# # factorial method 2
# n=int(input("enter number"))
# f=1
# for i in range(1,n+1):
#   f=f*i
# print(f"faactorial number of {n} is {f}")

# break
# name=["om","ravi","rahul","pooja","rohan","shiva"]
# for i in range(len(name)):
#   if name[i]=="rahul":
#    print(f"{name[i]} is on {i} index")
#    break
# else:
#   print("not found")

# continue 
# printing name which dont start with r
# 1) without variable
# name=["om","ravi","rahul","pooja","rohan","shiva"]
# for i in range(len(name)):
#  if name[i][0]=="r":
#     continue
#  print(name[i])

# 2 with variable storing
# name=["om","ravi","rahul","pooja","rohan","shiva"]
# a=[]
# for i in range(len(name)):
#  if name[i][0]=="r":
#     continue
#  a.append(name[i])
#  print(a)

# nested for loop
# n=int(input("enter"))
# for i in range(1,n+1):
#   print(f"table of {i}")
#   for j in range(1,11):
#     print(f"{i}*{j}={i*j}")

# for i in range(1,6):
#     for j in range(1,6):
#         print(i,j)

# for i in range(1,6):
#     for j in range(1,6):
#         print(i,end=" ")
#     print()

  
# for i in range(1,6):
#     for j in range(1,6):
#         print(j,end=" ")
#     print()

# for i in range(1,6):
#     for j in range(1,6):
#         if i>=j:
#          print("*",end=" ")
#     print()

# count total letters are there in words which start with r

# name=["om","ravi","rahul","pooja","rohan","shiva"]
# total_i=0
# for i in range(len(name)):
#  if name[i][0]=="r":
# #     total_i=total_i+len(name[i])
# #     print(total_i)

# for i in range(1,6):
#     for j in range(i):
#         if i>=j:
#          print("*",end=" ")
#     print()

# for i in range(1,6):
#     for j in range(1,6):
#         if i<=j:
#          print("*",end=" ")
#     print()

# for i in range(1,6):
#     for j in range(1,6):
#         if j>=6-i:
#          print("*",end=" ")
#     print()


# lst=[2,3,4,5,6,[11,22,33]] 
# com_lst=[]
# for i in lst:
#    if type(i)!=list:
#       com_lst.append(i)
   
#    else:
#         com_lst.extend(i)
# print(com_lst)

# finding the index of two numbers in list which give sum of 16
# lst=[2,3,4,5,6,11,22,33,12] 
# for i in range(len(lst)):
#     for j in range(len(lst)):
#         if lst[i]+lst[j]==16:
#             print(f"{lst[i]}+{lst[j]}={lst[i]+lst[j]} an index is{i},{j}")


# making square of given list
  
# lst=[2,3,4,5,6,11,22,33,12] 
# a=[]
# for i in lst:
#     i=i*i
#     a.append(i)
#     print(a)

# ls=[3,4,5,6,7,15,17,9,10]
# target=21
# for i in range(len(ls)):
#     for j in range(i+1,len(lst)):
#        if ls[i]+ls[j]==target:
#             print(i,j)

# lst1=[2,3,5.5,4,9,7,5,"a","b"]
# a=[]
# s=[]
# f=[]
# for i in lst1:
#     if type(i)==int:
#         a.append(lst1)
#     elif type(i)==str:
#         s.append(i)
#     elif type(i)==float:  
#          f.append(i)
# print(f)
# print(s)
# print(a)


# separting and adding that elements of list with doing flattenlist 
# lst2=[2,3,5.5,4,9,[111,222,"om","rahul"],7,5,"a","b"]
# i=0
# l=[]
# for i in range(len(lst2)):
#     if type(lst2[i])!=list:
#         l.append(lst2[i])
#     else:
#         l.extend(lst2[i])

# print(l)

# a=[]
# s=[]
# f=[]
# for i in lst2:
#     if type(i)==int:
#         a.append(i)
#     elif type(i)==str:
#         s.append(i)
#     elif type(i)==float:  
#          f.append(i)
# print(f)
# print(s)
# print(a)

# without doing flatten list

# a=[]
# s=[]
# f=[]
# for i in lst2:
#     if type(i)==int:
#         a.append(i)
#     elif type(i)==str:
#         s.append(i)
#     elif type(i)==float:  
#          f.append(i)
#     elif type(i)==list:
#         for j in i:
#             if type(j)==int:
#                  a.append(j)
#             elif type(j)==str:
#               s.append(j)
#             elif type(j)==float:  
#                  f.append(j)

# print(f)
# print(s)
# print(a)


# checking prime numbers

# n=int(input("enter number"))
# if n>1:
#     print("not prime")
# for i in range(2,n):
#     if n%i==0:
#         print("not prime")
        
# else:
#         print("prime")
    

# printing pyramid star structure

# for i in range(1,5):
#     for j in range(1,8):
#         if j>=5-i and j<=3+i:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# reverse of pyramid

for i in range(1,5):
    for j in range(1,8):
        if j>=i and j<=8-i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
   
   
