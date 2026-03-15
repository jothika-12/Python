# def fun(max):
#     count=1
#     while count <= max:
#         yield count
#         count+=1

# result=fun(5)
# for n in result:
#     print(n)

s=(x*x for x in range(1,6))
for i in s:
    print(i)