# def createGraph(V,edges):
#     mat=[[0 for _ in range(V)]for _ in range (V)]

#     for it in edges:
#         u=it[0]
#         v=it[1]
#         mat[u][v]=1

#         # mat[v][u]=1
#     return mat

# if __name__=="__main__":
#     V=3
#     edges=[[1,0],[2,0],[1,2]]
#     mat=createGraph(V,edges)

#     print("matrxi")
#     for i in range(V):
#         for j in range(V):
#             print(mat[i][j],end=" ")
#         print()

# def createGraph(V,edges):
#     adj=[[]for _ in range(V)]

#     for it in edges:
#         u=it[0]
#         v=it[1]
#         adj[u].append(v)

#         # adj[v].append(u)
#     return adj

# if __name__=="__main__":
#     V=3

#     edges=[[1,0],[1,2],[2,0]]
#     adj=createGraph(V,edges)

#     print("list")
#     for i in range(V):
#         print(f"{i}:",end=" ")
#         for j in adj[i]:
#             print(j,end=" ")
#         print()

def Rec(adj,visited,s,res):
    visited[s]=True
    res.append(s)

    for i in adj[s]:
        if not visited[i]:
            Rec(adj,visited,i,res)

def df(adj):
    visited=[False]*len(adj)
    res=[]
    Rec(adj,visited,0,res)
    return res

def addEdge(adj,u,v):
    adj[u].append(v)
    adj[v].append(u)

if __name__=="__main__":
    V=5
    adj=[]

    for i in range (V):
        adj.append([])

    addEdge(adj,1,2)
    addEdge(adj,1,0)
    addEdge(adj,2,0)
    addEdge(adj,2,3)
    addEdge(adj,2,4)

    res=df(adj)
    for node in res:
        print(node,end=" ")