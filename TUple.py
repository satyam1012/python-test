
# tuple is the unmutable means it cant be changed 
# defined in round braces
# if you really need to change tuple then you can change it by type conversion
# there we have only two functions index and count so here we cant perform other

tup=(1,2,3,4,5,6,7)
print(tup)

print(tup.count(4))

# type conversion

sam=1
print(type(sam))

sam1=str(sam)
print(type(sam1))

# now changing data by type conversion

name=("satyam","ganesh")
print(name)

name1=list(name)
print(name1)

name1.append("omkar")
print(name1)

name=tuple(name1)

print(name)