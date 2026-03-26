from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    print(queue)
    visited = set([start])

    while queue:                            
        node, path = queue.popleft()

        if node == goal:
            return ' -> '.join(path)
        for nodes in graph[node]:
            if nodes not in visited:
                visited.add(nodes)        
                queue.append((nodes, path + [nodes]))
                print(queue)
    return None                            
print(bfs(graph, 'A', 'E'))

def traversal(graph,start):
    queue=deque()
    queue.append((start,[start]))
    visited=set()
    order=[]
    while queue:
        node,path=queue.popleft()
        order.append(node)
        for nodes in graph[node]:
            if nodes not in visited:
                visited.add(nodes)
                queue.append((nodes,path+[nodes])) 
    return order
print(traversal(graph,'A'))



