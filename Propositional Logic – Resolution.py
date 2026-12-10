
# Propositional Logic using Resolution

def remove_implication(expr):
    result = []
    i = 0

    while i < len(expr):
        if expr[i] == '>':
            result.append('|')
            i += 1
        elif i + 1 < len(expr) and expr[i] == '~':
            result.append(expr[i])
            i += 1
        else:
            result.append(expr[i])
            i += 1

    return "".join(result)


def resolution(c1, c2):
    new_clauses = []

    for literal in c1:
        opposite = ("~" + literal if not literal.startswith("~")
                    else literal[1:])

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})
            new_clauses.append(new_clause)

    return new_clauses


def prove(kb, query):

    clauses = []

    # Convert KB statements into clauses
    for statement in kb:
        statement = statement.replace(" ", "")
        statement = remove_implication(statement)

        for part in statement.split("&"):
            clause = set(part.split("|"))
            clauses.append(clause)

    # Negate the query
    clauses.append({"~" + query})

    print("\nInitial Clauses:", clauses)

    while True:
        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                results = resolution(clauses[i], clauses[j])

                for clause in results:

                    if not clause:
                        print("\nEmpty Clause Found!")
                        print("Query is PROVED!")
                        return

                    if clause not in clauses and clause not in new_clauses:
                        new_clauses.append(clause)

        if not new_clauses:
            print("\nQuery cannot be proved!")
            return

        clauses.extend(new_clauses)

        print("New Clauses:", new_clauses)


# User Input
n = int(input("Enter number of KB statements: "))

kb = []

for i in range(n):
    statement = input("Enter KB statement: ")
    kb.append(statement)

query = input("Enter query: ")

prove(kb, query)
