# while loop is used when we have limited or unlimited output

# i=0
# while i<=10:
#     print(i)
#     i=i+1

# lst=[2,3,4,5,6,[11,22,33]] 
# i=0
# while i<len(lst):
#     print(i,lst[i])
#     i=i+1

# combining two list or nested list

# i=0
# l=[]
# while i<len(lst):
#     if type(lst[i])!=list:
#         l.append(lst[i])
#     else:
#         l.extend(lst[i])
#     i=i+1
# print(l)
    

# text="python"
# print(text[-1:-6])


# break 

i=1
while i<=10:
    if i==6:
        break
    print(i)
    i=i+1

# continue
j=1
while j<=10:
    if j==6:
        j=j+1
        continue
    print(j)
    j=j+1

i=1
while i<=10:
    if i==6:
        i=i+1
        continue
    print(i)
    i=i+1