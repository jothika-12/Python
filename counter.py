from collections import Counter

num=[1,2,2,3,3,3,4,4,4]
c=Counter(num)
print(c)

d=Counter({1:2,2:3,3:1})
print(d)

s=Counter('hello')
print(s)

print(c[5])

c.update([2,3,5])
print(c)

itmes=list(c.elements())
print(itmes)

common=c.most_common(2)
print(common)

c.subtract([3,4,5])
print(c)

c1=Counter([1,2,2,3])
c2=Counter([2,3,3,4])
# print(c1+c2)
# print(c1-c2)
# print(c1|c2)
print(c1&c2)
