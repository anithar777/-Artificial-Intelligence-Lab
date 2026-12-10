
def dls(graph, node, goal, depth, path):

    if node == goal:
        return path

    if depth == 0:
        return None

    for neighbor in graph[node]:

        if neighbor not in path:

            result = dls(
                graph, neighbor, goal,
                depth - 1, path + [neighbor]
            )

            if result:
                return result

    return None

def ids(graph, start, goal):

    for depth in range(len(graph) + 1):

        print("Searching at depth:", depth)

        result = dls(graph, start, goal, depth, [start])

        if result:
            print("\nGoal Found!")
            print("Path:", result)
            return

    print("\nGoal Not Found!")

# User Input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node name: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

for i in range(e):
    u, v = input("Enter edge (A B): ").split()

    graph[u].append(v)
    graph[v].append(u)

start = input("Enter starting node: ")
goal = input("Enter goal node: ")

if start not in graph or goal not in graph:
    print("Invalid starting or goal node!")

else:
    ids(graph, start, goal)
