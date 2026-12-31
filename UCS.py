def ucs(graph, start, goal):
    queue = [(0, start, [start])]
    visited = []
    while queue:
        queue.sort(key=lambda x: x[0])
        cost, node, path = queue.pop(0)
        if node == goal:
            return path, cost
        if node not in visited:
            visited.append(node)
            for neighbour, weight in graph[node]:
                if neighbour not in visited:
                    queue.append((cost + weight, neighbour, path + [neighbour]))
    return None, None
graph = {}
n = int(input("Enter number of nodes: "))
for i in range(n):
    node = input("Enter node: ")
    graph[node] = []
e = int(input("Enter number of edges: "))
for i in range(e):
    a, b, w = input("Enter edge and cost: ").split()
    graph[a].append((b, int(w)))
start = input("Enter starting node: ")
goal = input("Enter goal node: ")
path, cost = ucs(graph, start, goal)
print("Shortest Path:", path)
print("Total Cost:", cost)
