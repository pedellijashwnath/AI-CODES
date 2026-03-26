# ============================================
# TSP - TRAVELLING SALESMAN PROBLEM
# ============================================

# dist[i][j] = cost to travel from city i to city j
dist = [
    [0,  10, 15, 20],   # A to A, B, C, D
    [10,  0, 25, 30],   # B to A, B, C, D
    [15, 25,  0, 35],   # C to A, B, C, D
    [20, 30, 35,  0]    # D to A, B, C, D
]

n  = len(dist)
cities = ['A', 'B', 'C', 'D']

best_cost = [float('inf')]
best_path = [[]]

def tsp(current, visited, path, cost):

    # base case - all cities visited
    if len(visited) == n:
        total = cost + dist[current][0]        # return to start
        path_with_return = path + [cities[0]]  # add start city at end

        print(f"  Route: {' -> '.join(path_with_return)}  | cost: {total}")

        if total < best_cost[0]:
            best_cost[0] = total
            best_path[0] = path_with_return
        return

    # try every unvisited city
    for next_city in range(n):
        if next_city not in visited:
            visited.add(next_city)
            tsp(
                next_city,
                visited,
                path + [cities[next_city]],
                cost + dist[current][next_city]
            )
            visited.remove(next_city)   # backtrack


# start from city A (index 0)
tsp(0, {0}, ['A'], 0)

print(f"\n  Best Route : {' -> '.join(best_path[0])}")
print(f"  Best Cost  : {best_cost[0]}")