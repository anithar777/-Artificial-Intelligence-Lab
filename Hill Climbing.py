
# Hill Climbing Algorithm

# Get number of states
n = int(input("Enter number of states: "))

values = {}

# Get state names and their values
for i in range(n):
    state = input("Enter state name: ")
    value = int(input("Enter value: "))
    values[state] = value

# Get connections between states
graph = {}

for state in values:
    graph[state] = []

e = int(input("Enter number of connections: "))

for i in range(e):
    u, v = input("Enter connected states: ").split()

    graph[u].append(v)
    graph[v].append(u)

# Hill Climbing Function
def hill_climbing(start):

    current = start

    while True:
        print("\nCurrent State:", current)
        print("Current Value:", values[current])

        best = current

        for neighbor in graph[current]:

            if values[neighbor] > values[best]:
                best = neighbor

        if best == current:
            print("\nNo better neighbour found!")
            break

        current = best

    print("\nBest State:", current)
    print("Maximum Value:", values[current])

# User Input
start = input("\nEnter starting state: ")

if start in values:
    hill_climbing(start)
else:
    print("Invalid starting state!")
