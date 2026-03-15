# queue=[]
# queue.append('a')
# queue.append('b')
# queue.append('c')
# print(queue)
# print(queue.pop(0))
# print(queue.pop(0))
# print(queue.pop(0))
# print(queue)

# from collections import deque
# q=deque()
# q.append('a')
# q.append('b')
# q.append('c')
# print(q)
# print(q.popleft())
# print(q.pop())

from queue import Queue
q=Queue(maxsize=3)
q.put('a')
q.put('b')
q.put('c')
print(q.full())
print(q.get())
print(q.get())
print(q.get())
print(q.empty())