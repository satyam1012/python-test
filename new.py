# # f_name="satyam"
# # l_name="vibhute"
# # full_name=f_name+" "+l_name
# # print(f"my name is {full_name}")

# # a=int(input("enter a"))
# # print(a)

# # lst=[2,3.3,4,"satyam",0]
# # print(lst)
# # print(type(lst))

# # # Functions of pyton used in python

# # # 1 append= used to add single Argument values at end of the list
# # print(lst[2],lst[-2])
# # lst.append(50)
# # print(lst)

# # # 2 extend= used to add multiple argumnet values at the end of list
# # lst.extend([30,20])
# # print(lst)

# # nested list

n_lst=[2,6,4,5,9,[20,10,40,[11,12,16]]]
# # print(n_lst)

# # a=n_lst[4]
# # print(type(a))
# # print(a)

# # n_lst[4]
# # print(n_lst)

# # a1=n_lst[5][1]
# # print(a1)

# # n_lst[-1]
# # print(n_lst)

# print(n_lst[5][3][1])


# # 3 index = this is used to find index of the list element

# print(n_lst.index(9))

# # 4 insert = this is used to add element in list with specific position
# n_lst.insert(3,100)
# print(n_lst)

# # 5 remove = this function is used to remove value or element from the list
# n_lst.remove(100)
# print(n_lst)

# # 6 pop = used to remove last value or element in list

# n_lst.pop()
# print(n_lst)

# # 7 sort = this is used to sort the list
# n_lst.sort()
# print(n_lst)

# # 8 reverse = this is used to sort list in decending oreder
# n_lst.reverse()
# print(n_lst)

# 9 count how many time that element apears in list 

# print(n_lst.count(2))

# # shallow copy = in this if we try to update or change in copied list then it will automatically change original list also
# import copy
# ls=[1,2,3,4,5,6,7,8,9,4,[4,8,9]]
# c_lst=copy.copy(ls)
# print(c_lst)

# c_lst[10][2]=15
# print(c_lst)
# print(ls) # here original list also changed so it is called as the shallow copy

# now Deep copy
# import copy
# ls=[1,2,3,4,5,6,7,8,9,4,[4,8,9]]
# cl=copy.deepcopy(ls)
# print(cl)

# cl[10][2]=60
# print(cl)
# print(ls)# here changes only occured in the copied list

# slicing in list
# syntax= (stating)
lis=[1,2,3,4,5,6,7,8,9]
print(lis[1:4])

print(lis[-8:-5])
print(lis[1:7:1])
print(lis[1:7:2])

print(lis[-2:-5:-1])
print(lis[:]) # this will show total list

print(lis[:4])
print(lis[4:])
print(lis[::-1]) # reverse total list
print(lis[::1])
print(lis[-1:-10:-1])

# for odd numbers

print(lis[0:10:2])
