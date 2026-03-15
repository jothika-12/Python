s1='hello'
s2="world"
s3="""i am learning
python string"""

print(s1[0])
print(s1[-2])

print(s1[::-1])

s4="H"+s1[1:]
print(s4)

del s4

s4= s1.replace("hello","worlds")
print(s4)

s=" hello world "
print(len(s))
print(s.upper())
print(s.lower())
print(s.strip())
print(s1+" "+s2)
print(s*3)

print("world"  not in s)
print(r"hello \t world")