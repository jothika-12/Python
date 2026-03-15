d1={1:'hello',2:'world',3:'hello'}
print(d1)

print(d1[1])
print(d1.get(3))

d1[4]="hi"
print(d1)

d1[3]="python"
print(d1)

del d1[4]
print(d1)

d1.pop(3)
print(d1)

d1.popitem()
print(d1)

d1.clear()
print(d1)

d={1:"hello",2:"world",3:{'A':1,'B':2}}
print(d)

print(len(d))

print("hello" in d)

print(d.keys())
print(d.values())

keys=[1,2,3]
values=["hello","world","hi"]
result=dict(zip(keys,values))
print(result)