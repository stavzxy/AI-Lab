# Week 7: Unification in first-order logic
# Variables are lowercase strings, constants are capitalised,
# compound terms are tuples such as ('Knows', 'John', 'x').

def is_var(t):
    return isinstance(t, str) and t[0].islower()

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
    if occurs(v, t, theta):                      # occurs check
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
        for a, b in zip(x[1:], y[1:]):           # same symbol and arity: unify argument by argument
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None                                  # different symbols/constants or arity

def fmt(t):
    return f'{t[0]}({", ".join(fmt(a) for a in t[1:])})' if isinstance(t, tuple) else t

if __name__ == '__main__':
    tests = [
        (('Eats', 'x', 'Apple'), ('Eats', 'Riya', 'y')),
        (('P', 'x', ('F', 'y')), ('P', 'A', ('F', ('G', 'z')))),
        (('Knows', 'John', 'x'), ('Knows', 'y', ('Mother', 'y'))),
        (('Knows', 'John', 'x'), ('Knows', 'x', 'Elisabeth')),
        (('P', 'x', ('H', 'y')), ('P', 'A', ('F', 'z'))),
        (('Q', 'x'), ('Q', ('F', 'x'))),
    ]
    for a, b in tests:
        theta = unify(a, b, {})
        result = 'FAIL' if theta is None else '{' + ', '.join(f'{fmt(v)}/{k}' for k, v in theta.items()) + '}'
        print(f'Unify({fmt(a)}, {fmt(b)}) = {result}')
