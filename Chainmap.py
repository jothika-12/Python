from collections import ChainMap

d1={'a':1,'b':2,'c':3}
d2={'d':2,'e':3}
d3={'f':4,'h':5}

c=ChainMap(d1,d2)
print(c)

# print(c.maps)
# print(list(c.keys()))
# print(list(c.values()))

c1=c.new_child(d3)
print(c1)

c1.maps=reversed(c1.maps)
print(c1)