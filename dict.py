# Dictionary in python
# it is defined in the curly brackets
# here index is not availble
# here it is in key:values format

dct={"name":"satyam","age":22,"city":"latur"}
print(dct)

print(dct["age"])

dct["age"]=25
print(dct["age"])

print(dct,type(dct))

a=dct.keys()
print(a,type(a))

b=dct.values()
print(a,type(b))

dct.popitem()
print(dct)

dct.pop("name")
print(dct)

# value=dct.setdefault("roll",34)
# print(value)

# print(dct)
value=dct.setdefault("roll",10)
print(value)
print(dct)

