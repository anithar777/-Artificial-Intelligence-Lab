
# A* Search Algorithm

graph = {}
h = {}

# Enter number of nodes
n = int(input("Enter number of nodes: "))

# Initialize graph
for i in range(n):
    node = input("Enter node name: ")
    graph[node] = []

# Enter edges and costs
e = int(input("Enter number of edges: "))

for i in range(e):
    u, v, cost = input(
        "Enter edge and cost (A B 2): "
    ).split()

    cost = int(cost)

    graph[u].append((v, cost))
    graph[v].append((u, cost))

# Enter heuristic values
print("\nEnter heuristic values:")

for node in graph:
    h[node] = int(input("h(" + node + "): "))

# A* Algorithm
def astar(start, goal):

    open_list = [(h[start], 0, start, [start])]
    best_cost = {start: 0}

    while open_list:

        open_list.sort()

        f, g, node, path = open_list.pop(0)

        if g != best_cost[node]:
            continue

        print("Visiting:", node)

        if node == goal:
            print("\nGoal Found!")
            print("Shortest Path:", path)
            print("Total Cost:", g)
            return

        for neighbor, cost in graph[node]:

            new_g = g + cost

            if new_g < best_cost.get(neighbor, float('inf')):

                best_cost[neighbor] = new_g
                new_f = new_g + h[neighbor]

                open_list.append(
                    (new_f, new_g, neighbor,
                     path + [neighbor])
                )

    print("Path not found!")


# User Input
start = input("\nEnter starting node: ")
goal = input("Enter goal node: ")

if start not in graph or goal not in graph:
    print("Invalid starting or goal node!")

elif any(v not in graph for edges in graph.values()
         for v, cost in edges) or any(
             cost < 0 for edges in graph.values()
             for v, cost in edges):
    print("Invalid graph or negative edge cost!")

else:
    astar(start, goal)
