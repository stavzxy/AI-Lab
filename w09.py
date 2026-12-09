# Week 9: Resolution in FOL - prove "John likes peanuts"
# Clauses are converted to CNF by hand (as in the lab); the program does the refutation.

def is_var(t):
    return isinstance(t, str) and t[0].islower()

def subst(theta, t):
    if is_var(t):
        return subst(theta, theta[t]) if t in theta else t
    if isinstance(t, tuple):
        return (t[0],) + tuple(subst(theta, a) for a in t[1:])
    return t

def occurs(v, t, theta):
    if v == t:
        return True
    if is_var(t) and t in theta:
        return occurs(v, theta[t], theta)
    if isinstance(t, tuple):
        return any(occurs(v, a, theta) for a in t[1:])
    return False

def unify_var(v, t, theta):
    if v in theta:
        return unify(theta[v], t, theta)
    if is_var(t) and t in theta:
        return unify(v, theta[t], theta)
    if occurs(v, t, theta):
        return None
    return {**theta, v: t}

def unify(x, y, theta):
    if theta is None:
        return None
    if x == y:
        return theta
    if is_var(x):
        return unify_var(x, y, theta)
    if is_var(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y) and x[0] == y[0]:
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None

# literal = (negated?, atom); clause = frozenset of literals
C = lambda *lits: frozenset(lits)
N = lambda *atom: (True, tuple(atom))
P = lambda *atom: (False, tuple(atom))

KB = [
    C(N('food', 'x'), P('likes', 'John', 'x')),
    C(P('food', 'Apple')),
    C(P('food', 'Vegetables')),
    C(N('eats', 'y', 'z'), P('killed', 'y'), P('food', 'z')),
    C(P('eats', 'Anil', 'Peanuts')),
    C(P('alive', 'Anil')),
    C(N('eats', 'Anil', 'w'), P('eats', 'Harry', 'w')),
    C(P('killed', 'g'), P('alive', 'g')),
    C(N('alive', 'k'), N('killed', 'k')),
]
NEGATED_GOAL = C(N('likes', 'John', 'Peanuts'))

def rename(clause, n):                      # standardise variables apart
    def r(t):
        if is_var(t):
            return f'{t}{n}'
        if isinstance(t, tuple):
            return (t[0],) + tuple(r(a) for a in t[1:])
        return t
    return frozenset((neg, r(atom)) for neg, atom in clause)

def canon(clause):                          # for spotting repeated clauses
    names = {}
    def r(t):
        if is_var(t):
            return names.setdefault(t, f'v{len(names)}')
        if isinstance(t, tuple):
            return (t[0],) + tuple(r(a) for a in t[1:])
        return t
    return frozenset((neg, r(atom)) for neg, atom in sorted(clause, key=str))

def resolve(c1, c2):
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0]:              # complementary signs
                theta = unify(l1[1], l2[1], {})
                if theta is not None:
                    rest = (c1 - {l1}) | (c2 - {l2})
                    yield frozenset((n, subst(theta, a)) for n, a in rest), theta

def fmt_atom(a):
    return f'{a[0]}({", ".join(fmt_atom(t) if isinstance(t, tuple) else t for t in a[1:])})'

def fmt(clause):
    if not clause:
        return '{ }'
    return ' V '.join(('~' if n else '') + fmt_atom(a) for n, a in sorted(clause, key=str))

def prove(kb, negated_goal, limit=3000):
    clauses = [(c, None) for c in kb] + [(negated_goal, None)]
    seen = {canon(c) for c, _ in clauses}
    sos, counter = len(clauses) - 1, 0      # set of support: start from the negated goal
    while sos < len(clauses) and len(clauses) < limit:
        for j in range(len(clauses)):
            if j == sos:
                continue
            counter += 2
            c1 = rename(clauses[sos][0], counter)
            c2 = rename(clauses[j][0], counter + 1)
            for res, theta in resolve(c1, c2):
                key = canon(res)
                if key in seen:
                    continue
                seen.add(key)
                clauses.append((res, (sos, j, theta)))
                if not res:
                    show_proof(clauses, len(clauses) - 1)
                    return True
        sos += 1
    return False

def show_proof(clauses, k):
    order = []
    def walk(i):
        if clauses[i][1] is None or i in order:
            return
        a, b, _ = clauses[i][1]
        walk(a); walk(b)
        order.append(i)
    walk(k)
    for i in order:
        a, b, theta = clauses[i][1]
        print(f'resolve  [{fmt(clauses[a][0])}]  with  [{fmt(clauses[b][0])}]')
        print(f'    -> {fmt(clauses[i][0])}')
    print('Empty clause derived, hence proved.')

if __name__ == '__main__':
    print('John likes peanuts proved:', prove(KB, NEGATED_GOAL))
