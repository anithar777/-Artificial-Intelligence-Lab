import heapq

def a_star_graph(graph, start, goal, heuristic):
    open_set = [(heuristic[start], start)]
    came_from = {}
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0

    while open_set:
        current_f, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1], g_score[goal]

        if current_f > g_score[current] + heuristic[current]:
            continue

        for neighbor, weight in graph.get(current, []):
            tentative_g = g_score[current] + weight
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic[neighbor]
                heapq.heappush(open_set, (f_score, neighbor))

    return None, float('inf')

# Undirected graph from the image
graph = {
    'a': [('b', 4), ('c', 3)],
    'b': [('a', 4), ('f', 5), ('e', 12)],
    'c': [('a', 3), ('d', 7), ('e', 10)],
    'd': [('c', 7), ('e', 2)],
    'e': [('b', 12), ('c', 10), ('d', 2), ('z', 5)],
    'f': [('b', 5), ('z', 16)],
    'z': [('e', 5), ('f', 16)]
}

# Heuristic values (orange numbers)
heuristics = {
    'a': 14,
    'b': 12,
    'c': 11,
    'd': 6,
    'e': 4,
    'f': 11,
    'z': 0
}

path, total_cost = a_star_graph(graph, 'a', 'z', heuristics)
print(f"Shortest Path: {' -> '.join(path)}")  # Output: a -> c -> d -> e -> z
print(f"Total Cost: {total_cost}")             # Output: 17
