
from itertools import product

# Evaluate logical expression
def evaluate(expression, model):
    for symbol in sorted(model, key=len, reverse=True):
        expression = expression.replace(symbol, str(model[symbol]))

    expression = expression.replace("&", " and ")
    expression = expression.replace("|", " or ")
    expression = expression.replace("~", " not ")
    expression = expression.replace(">", " <= ")

    return eval(expression)


# User Input
kb = input("Enter Knowledge Base: ")
query = input("Enter Query: ")

# Find propositional symbols
symbols = sorted(set(
    ch for ch in kb + query if ch.isalpha()
))

entailed = True

print("\nTruth Table:")

# Generate all possible combinations
for values in product([False, True], repeat=len(symbols)):

    model = dict(zip(symbols, values))

    kb_result = evaluate(kb, model)
    query_result = evaluate(query, model)

    print(model, "KB:", kb_result, "Query:", query_result)

    if kb_result and not query_result:
        entailed = False

if entailed:
    print("\nQuery is ENTAILED by Knowledge Base.")
else:
    print("\nQuery is NOT ENTAILED by Knowledge Base.")
