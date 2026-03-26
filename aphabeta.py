import heapq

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
    'G': 9,
}

def alpha_beta(node, is_maximizing, alpha, beta):

    # base case - leaf node
    if not graph[node]:
        return scores[node]

    children = graph[node]

    if is_maximizing:
        best = float('-inf')
        for child in children:
            val = alpha_beta(child, False, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha:
                print(f"  PRUNED at {node} after checking {child}! alpha={alpha}, beta={beta}")
                break
        return best

    else:
        best = float('inf')
        for child in children:
            val = alpha_beta(child, True, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha:
                print(f"  PRUNED at {node} after checking {child}! alpha={alpha}, beta={beta}")
                break
        return best


result = alpha_beta('A', True, float('-inf'), float('inf'))
print(f"Best score: {result}")