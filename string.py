s="I am satyam vibhute"
print(s)

print(s[0])

print(s[1])

a=[1,2,3,"shivam"]
print(a[3][0])

print(s[::-1])

print(s.count("a")) # it will give index

print(len(s)) # it will find the length of string

print(s.isupper()) # it will check is total string is in capital format

print(s.islower()) # it will check is total string is in small format

print(s.lower()) # it will convert total string in to small letters

print(s.upper())# it will convert total string into capital letters

print(s.capitalize()) # it will capital first letter of total string

print(s.title()) # it will capital first letter of each word

print(s.endswith("e")) # it checks is string end with that given letter

print(s.startswith("c")) # it checks is string start with that given letter

s1="1234"
print(s1.isdigit()) # it will check is all string is numeric

s2="112chedg"
print(s2.isalnum()) # it will check is there combination of alphabets and numeric

s3=" "
print(s3.isspace()) # it will check is there total is space

s4="  satya "
print(s4.strip()) # it will remove space from string

print(s4.lstrip()) # it will remove left side space


print(s4.rstrip()) # it will remove right side space

print(s.split()) # it will separate all values by default from space

ss="i am satyam vibhute"
print(ss.split("-"))  # it will separate values by hypen(-)

"-".join(ss)
print(ss) # it will join total string with the hypen

s7="my-name-is-om-yadav"
s7=" ".join((s7.split("-")[::-1]))
print(s7)

