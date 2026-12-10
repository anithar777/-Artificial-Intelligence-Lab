
# Forward Chaining in First Order Logic

def parse_atom(atom):
    name = atom[:atom.index("(")]
    args = atom[atom.index("(") + 1:atom.index(")")]
    return name, args.split(",")


def match(pattern, fact, substitution):
    if pattern[0] != fact[0]:
        return False

    if len(pattern[1]) != len(fact[1]):
        return False

    for x, y in zip(pattern[1], fact[1]):

        if x.islower():
            if x in substitution:
                if substitution[x] != y:
                    return False
            else:
                substitution[x] = y

        elif x != y:
            return False

    return True


def forward_chaining(facts, rules):

    changed = True

    while changed:
        changed = False

        for body, head in rules:

            def apply_rule(index, substitution):

                if index == len(body):
                    new_fact = (
                        head[0],
                        tuple(substitution.get(x, x)
                              for x in head[1])
                    )

                    if new_fact not in facts:
                        facts.append(new_fact)
                        print("New Fact:", new_fact)
                        return True

                    return False

                for fact in facts[:]:
                    new_sub = substitution.copy()

                    if match(body[index], fact, new_sub):
                        if apply_rule(index + 1, new_sub):
                            return True

                return False

            while apply_rule(0, {}):
                changed = True

    return facts


# User Input
facts = []

n = int(input("Enter number of facts: "))

for i in range(n):
    atom = input("Enter fact: ")
    name, args = parse_atom(atom)
    facts.append((name, tuple(args)))


rules = []

r = int(input("Enter number of rules: "))

for i in range(r):
    rule = input("Enter rule (A(x)&B(x)->C(x)): ")
    left, right = rule.split("->")

    body = [parse_atom(x) for x in left.split("&")]
    head = parse_atom(right)

    rules.append((body, head))


query = input("Enter query: ")
query = parse_atom(query)

print("\nApplying Forward Chaining...")

result = forward_chaining(facts, rules)

# Check Query
if any(
    fact[0] == query[0] and
    list(fact[1]) == query[1]
    for fact in result
):
    print("\nQuery Proved!")
else:
    print("\nQuery Not Proved!")
