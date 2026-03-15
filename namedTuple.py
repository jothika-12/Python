from collections import namedtuple

Student=namedtuple('Student',['name','age','dob'])

S=Student('xx','22','12345')
print(S[1])
print(S.name)
print(getattr(S,'dob'))

l=['yy','20','123466']
d={'name':'zzz','age':'19','dob':'123456'}
print(Student._make(l))
print(S._asdict())
print(Student(**d))

print(S._fields)
print(S._replace(name='aaa'))
print(Student.__new__(Student,'bb','10','1334436'))

N=Student('ccc','12','232045')
print(N.__getnewargs__())