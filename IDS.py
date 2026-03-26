graph={
    'A':['B','C'],
    'B':['D','E'],
    'C':['G','F'],
    'F':[],
    'D':[],
    'E':[],
    'G':[]
}
def DLS(graph,node,goal,limit,path,visited):
    if node==goal:
        return path
    if limit==0:
        return None
    for neigh in graph[node]:
        if neigh not in visited:
            visited.add(neigh)
            result=DLS(graph,neigh,goal,limit-1,path+[neigh],visited)
            if result is not None:
                return result
def IDS(graph,start,goal,max_Depth=10):
    for i in range(max_Depth):
        visited=set([start])
        result=DLS(graph,start,goal,i,[start],visited)
        if result is not None:
            return result
print(IDS(graph,'A','G'))



# def IDS(graph,start,goal,max_depth):
#     for i in range(max_depth):
#         visited=set([start])
#         path=[start]
#         result=DLS(graph,start,goal,i,path,visited)
#         if result is not None:
#             return result
# def DLS(graph,node,goal,limit,path,visited):
#     if node==goal:
#         return path
#     if limit==0:
#         return None
#     for neigh in graph[node]:
#         if neigh not in visited:
#             visited.add(neigh)
#             result=DLS(graph,neigh,goal,limit-1,path+[neigh],visited)
#             if result is not None:
#                 return result
            




















