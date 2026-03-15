from collections import OrderedDict
# import collections
od= OrderedDict()
od['apple']=1
od['banana']=2
od['cherry']=3

print(list(od.items()))

od['cherry']=4

for k,v in od.items():
    print(k,v)

od1=OrderedDict([('a',1),('b',2),('c',3)])
od2=OrderedDict([('b',2),('a',1),('c',3)])
print(od1==od2)

d2=OrderedDict(reversed(list(od1.items())))
print(d2)

r=od1.popitem(last=False)
print(r)

od2.move_to_end('b')
print(od2)
od2.move_to_end('b',last=False)
print(od2)

od2.pop('c')
print(od2)

od2['c']=3
print(od2)