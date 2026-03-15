s={10,20,50,30}
print(s)
s.add(30)
print(s)
s1={"hello",10,10.5,True,"for"}
print(end=" ")
print(s1)

# s2=s.union(s1)
s2=s|s1
print(s2)

a={1,2,3}
b={3,4,5}
print(a|b)  #union(b)
print(a&b)  #intersection(b)
print(b-a)  #difference(b)
print(a^b)

s2.clear()
print(s2)

print(max(a))
print(min(a))

s.remove(50)
print(s)

print(True in s1)
