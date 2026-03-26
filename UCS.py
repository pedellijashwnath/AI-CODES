import heapq
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2)],
    'C': [('D', 1), ('E', 3)],
    'D': [],
    'E': []
}

def ucs(graph,start,goal):
    pq=[]
    heapq.heappush(pq,(0,start,[start]))
    visited=set()
    while pq:
        cost,node,path=heapq.heappop(pq)
        if node in visited:
            continue
        else:
            visited.add(node)
        if node==goal:
            print("Goal reached",node)
            print("Cost to reach goal node: ",cost)
            print("path to reach goal node: ",'->'.join(path))
            return "goal node found successfully"
        for nodes,edge_cost in graph[node]:
            if nodes not in visited:
                heapq.heappush(pq,(cost+edge_cost,nodes,path+[nodes]))
    return "no goal node found"
print(ucs(graph,'A','E'))
