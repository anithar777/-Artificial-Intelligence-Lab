
from collections import deque

def get_neighbors(state):
    neighbors = []
    pos = state.index(0)

    moves = [-3, 3, -1, 1]

    for move in moves:
        new_pos = pos + move

        if 0 <= new_pos < 9:

            if move == -1 and pos % 3 == 0:
                continue

            if move == 1 and pos % 3 == 2:
                continue

            new_state = list(state)

            new_state[pos], new_state[new_pos] = (
                new_state[new_pos], new_state[pos]
            )

            neighbors.append(tuple(new_state))

    return neighbors


def solve(start, goal):
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for neighbor in get_neighbors(state):

            if neighbor not in visited:
                visited.add(neighbor)

                queue.append((neighbor, path + [neighbor]))

    return None


def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


print("ENTER INITIAL STATE (Use 0 for blank space)")
initial = tuple(map(int, input("Enter 9 numbers: ").split()))

print("\nENTER GOAL STATE")
goal = tuple(map(int, input("Enter 9 numbers: ").split()))

if (len(initial) != 9 or len(goal) != 9 or
    sorted(initial) != list(range(9)) or
    sorted(goal) != list(range(9))):

    print("Invalid input! Enter numbers 0 to 8 exactly once.")

else:
    print("\nInitial State:")
    display(initial)

    solution = solve(initial, goal)

    if solution:
        print("SOLUTION FOUND!")

        for step, state in enumerate(solution):
            print("Step", step)
            display(state)

        print("Total Moves:", len(solution) - 1)

    else:
        print("No solution exists!")
