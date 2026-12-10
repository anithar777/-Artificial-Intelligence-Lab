
# First Order Logic to CNF
# Supports a simple implication between two predicates

def convert_to_cnf(statement):

    statement = statement.replace(" ", "")

    if "->" not in statement:
        print("Enter an implication using ->")
        return

    parts = statement.split("->")

    if len(parts) != 2 or not parts[0] or not parts[1]:
        print("Invalid statement!")
        return

    left = parts[0]
    right = parts[1]

    print("\nOriginal Statement:")
    print(statement)

    print("\nStep 1: Remove Implication")

    print("~" + left + " OR " + right)

    print("\nStep 2: Move Negation Inward")

    print("~" + left + " OR " + right)

    print("\nStep 3: Remove Universal Quantifier")

    print("Final CNF:")

    print("(~" + left + " OR " + right + ")")


# User Input
statement = input("Enter FOL statement (Human(x)->Mortal(x)): ")

convert_to_cnf(statement)
