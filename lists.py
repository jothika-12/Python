a=[1,2,3,4,5]
b=["apple","banana","orange"]
c=[1,"hello",3.14,True]
print(a)

x=list((1,2,3,"apple"))
print(x)

y=[2]*5
print(y)

print(a[1:4])

z=[]
z.append(10)
print(z)
z.append(20)
print(z)
z.insert(0,1)
print(z)
z.extend([30,40,50])
print(z)

z[1]=2
print(z)

z.remove(1)
print(z)
z.pop(1)
print(z)
del z[0]
print(z)

mat=[[1,2,3],
     [4,5,6],
     [7,8,9]]
print(mat[1][2])

s=[x**2 for x in range(1,6)]
print(s)