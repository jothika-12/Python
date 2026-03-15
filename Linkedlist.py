# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None

import heapq
li=[25,20,15,30,40]
heapq.heapify(li)
# print(li)
# max_heap=[-n for n in li]
# heapq.heapify(max_heap)
# print(-max_heap[0])
# heapq.heappushpop(li,50)
# print(li)
# min=heapq.heappop(li)
# print(min)
# print(li)

# maxi=heapq.nsmallest(2,li)
# print(maxi)

min=heapq.heapreplace(li,5)
print(min)
print(li)

li2=[2,4,6,8]
li3=list(heapq.merge(li,li2))
print(li3)

