
graph = {
    'A': ['B', 'C'], 
    'B': ['D', 'E'],        
    'C': ['F', 'G'],        
    'D': [],               
    'E': [],               
    'F': [],               
    'G': [],                
}

scores = {
    'D': 3,
    'E': 5,
    'F': 2,
    'G': 9
}
def minmax(node,is_maxing):
    if not graph[node]:
        return scores[node]
    if is_maxing:
        best=float('-inf')
        for child in graph[node]:
            val=minmax(child,False)
            best=max(best,val)
        return best
    else:
        best=float('inf')
        for child in graph[node]:
            val=minmax(child,True)
            best=min(best,val)
        return best

def best_move(node):
    best_val=float('-inf')
    best_child=None
    for child in graph[node]:
        val=minmax(child,False)
        if val>best_val:
            best_val=val
            best_child=child
    return best_val,best_child
print(best_move('A'))
