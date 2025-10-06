# SET is defined in the curly braces
# it dont have any type of index
# it is declared in single variable
# in set when we take same value then it will print only single time and set also print elements with sorting with ascending order

se={1,2,3,4,5,6,8,9,8,5,6,1,2}
print(se)

se.add(10) # here it add value with ascending order
print(se)

se1=se.copy()
print(se1)

se.remove(1) # here you need to give exact value which is present in your set
print(se)

se.pop()
print(se) # here pop randomly delete value without index

se.discard(8)
print(se)

se.discard(8)
print(se)

s1={1,5,6,8,9}
s2={1,2,3,4,5,6,7}
print(f"{s1.union(s2)}---------->{s1|s2}") # it will combine both s1 and s2 set

print(f"{s1.intersection(s2)}---------->{s1&s2}") # it will show the common values in two set

print(f"{s1.difference(s2)}---------->{s1-s2}") # it will show different values present in s1 set which is diiferent from s2

print(f"{s2.difference(s1)}---------->{s2|s1}") # it will show diiferent values present in s2 from s1

print(f"{s1.symmetric_difference(s2)}---------->{s1^s2}")# it combines both different values from s1 to s2 and s2 to s1

s1.symmetric_difference_update(s2) #it update first set s1 with adding the symmetric difference values into it
print(s1)

s={1,2,3}
c={1,2,3,4,5,6,7}

print(s.issubset(c)) # here it check is s set's all values present in c set then it will called subset

print(c.issubset(s))

print(s.issuperset(c)) 

print(c.issuperset(s))