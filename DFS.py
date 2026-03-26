graph={
    'A':['B','C'],
    'B':['D','E'],
    'C':['G','F'],
    'F':[],
    'D':[],
    'E':[],
    'G':[]
}
# def dfs(graph,start,goal):
#     stack=[(start,[start])]
#     visited=set()
#     while stack:
#         node,path=stack.pop()
#         if node==goal:
#             return path
#         for nodes in graph[node]:
#             if nodes not in visited:
#                 visited.add(nodes)
#                 stack.append((nodes,path+[nodes]))
        
#     return None
# print(dfs(graph,'A','G'))

def dfs(graph,start,goal):
    stack=[start,[start]]
    visited=set([start])
    while stack:
        node,path=stack.pop()
        if node==goal:
            print("Found goal node sucessfully")
            print("path is: ",'->'.join(path))
            return ""
        for neigh in graph[node]:
            if neigh not in visited:
                visited.add(neigh)
                stack.append((neigh,path+[neigh]))
    return "not found"
        