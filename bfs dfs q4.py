def bfs(graph, start):
    visited = []
    queue = [start]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            queue.extend(graph[node])
    return visited
def dfs(graph, start):
    visited = []
    def visit(node):
        if node not in visited:
            visited.append(node)
            for n in graph[node]:
                visit(n)
    visit(start)
    return visited
graph = {}
n = int(input("Enter number of nodes: "))
for i in range(n):
    node = input("Enter node: ")
    graph[node] = []
e = int(input("Enter number of edges: "))
for i in range(e):
    a, b = input("Enter edge: ").split()
    graph[a].append(b)
    graph[b].append(a)
start = input("Enter starting node: ")
print("BFS:", bfs(graph, start))
print("DFS:", dfs(graph, start))
