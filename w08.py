# Week 8: Forward chaining in FOL - prove Criminal(Robert)
# The existential sentence is instantiated by hand into Owns(A, T1), Missile(T1).

def is_var(t):
    return t[0].islower()

def subst(theta, t):
    if isinstance(t, tuple):
        return (t[0],) + tuple(subst(theta, a) for a in t[1:])
    return theta.get(t, t) if is_var(t) else t

def match(pattern, fact, theta):
    """One-way match of a rule premise against a ground fact."""
    if len(pattern) != len(fact) or pattern[0] != fact[0]:
        return None
    theta = dict(theta)
    for p, f in zip(pattern[1:], fact[1:]):
        if is_var(p):
            if theta.get(p, f) != f:
                return None
            theta[p] = f
        elif p != f:
            return None
    return theta

def satisfy(premises, facts, theta):
    if not premises:
        yield theta
        return
    for f in sorted(facts):
        t = match(premises[0], f, theta)
        if t is not None:
            yield from satisfy(premises[1:], facts, t)

def fmt(t):
    return f'{t[0]}({", ".join(t[1:])})'

facts = {('American', 'Robert'), ('Missile', 'T1'), ('Owns', 'A', 'T1'), ('Enemy', 'A', 'America')}

rules = [   # (premises, conclusion)
    ([('American', 'p'), ('Weapon', 'q'), ('Sells', 'p', 'q', 'r'), ('Hostile', 'r')], ('Criminal', 'p')),
    ([('Missile', 'x'), ('Owns', 'A', 'x')], ('Sells', 'Robert', 'x', 'A')),
    ([('Missile', 'x')], ('Weapon', 'x')),
    ([('Enemy', 'x', 'America')], ('Hostile', 'x')),
]

def forward_chain(facts, rules, query):
    facts = set(facts)
    iteration = 0
    while True:
        iteration += 1
        new = set()
        for premises, conclusion in rules:
            for theta in satisfy(premises, facts, {}):
                c = subst(theta, conclusion)
                if c not in facts and c not in new:
                    new.add(c)
                    print(f'iteration {iteration}: {fmt(c)}   (theta = {theta})')
        if not new:
            return query in facts
        facts |= new
        if query in facts:
            return True

if __name__ == '__main__':
    print('Criminal(Robert) proved:', forward_chain(facts, rules, ('Criminal', 'Robert')))
