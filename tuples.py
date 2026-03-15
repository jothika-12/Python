t=('hello','world')
print(t)

l=[1,2,3]
print(tuple(l))
t1=tuple('hello')
print(t1)

t2=(t,t1)
print(t2)

t3=("hello" ,)*3
print(t3)

print(t3[0])
print(t3[1:2])

a,b,c=t3
print(a)
print(b)
print(c)

t4=(1,2,3,5,6)
t5=("hello","world")
t6=t4+t5
print(t6)
del t6

a,*b,c=t4
print(a)
print(b)
print(c)