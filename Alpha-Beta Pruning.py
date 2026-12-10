
# Alpha-Beta Pruning Algorithm

def alpha_beta(depth, node, maximizing,
               values, alpha, beta):

    if depth == max_depth:
        return values[node]

    if maximizing:

        best = float('-inf')

        for i in range(2):

            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                False,
                values,
                alpha,
                beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Branch Pruned!")
                break

        return best

    else:

        best = float('inf')

        for i in range(2):

            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                True,
                values,
                alpha,
                beta
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                print("Branch Pruned!")
                break

        return best


# User Input
max_depth = int(input("Enter tree depth: "))

if max_depth < 1 or max_depth > 10:
    print("Enter depth between 1 and 10.")

else:
    n = 2 ** max_depth

    values = []

    print("Enter", n, "leaf node values:")

    for i in range(n):
        value = int(input("Enter value: "))
        values.append(value)

    result = alpha_beta(
        0, 0, True,
        values,
        float('-inf'),
        float('inf')
    )

    print("\nOptimal Value:", result)
