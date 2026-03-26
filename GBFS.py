import heapq
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 1), ('G', 3)],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}
heuristic = {
    'A': 6,
    'B': 3,
    'C': 5,
    'D': 0, 
    'E': 4,
    'F': 2,
    'G': 1
}
def gbfs(graph,start,goal,heuristic):
    pq=[]
    visited=set()
    heapq.heappush(pq,(heuristic[start],start,[start]))
    while pq:
        h,node,path=heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        if node==goal:
            print("goal found")
            print("the path to find the goal node is: ",'->'.join(path))
            return "goal node successfully"
        for neigh,edge_cost in graph[node]:
            if neigh not in visited:
                heapq.heappush(pq,(heuristic[neigh],neigh,path+[neigh]))
    return "no goal found"
print(gbfs(graph,'A','D',heuristic))