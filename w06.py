# Week 6: Truth-table enumeration for propositional entailment
# KB: Q -> P,  P -> ~Q,  Q v R
from itertools import product

def implies(a, b):
    return (not a) or b

symbols = ['P', 'Q', 'R']
KB = [lambda m: implies(m['Q'], m['P']),
      lambda m: implies(m['P'], not m['Q']),
      lambda m: m['Q'] or m['R']]

def kb_true(m):
    return all(s(m) for s in KB)

def tt_check_all(alpha, symbols, model):
    if not symbols:
        return alpha(model) if kb_true(model) else True    # rows where KB is false are ignored
    first, rest = symbols[0], symbols[1:]
    return (tt_check_all(alpha, rest, {**model, first: True}) and
            tt_check_all(alpha, rest, {**model, first: False}))

def tt_entails(alpha):
    return tt_check_all(alpha, symbols, {})

queries = {
    'R':      lambda m: m['R'],
    'R -> P': lambda m: implies(m['R'], m['P']),
    'Q -> R': lambda m: implies(m['Q'], m['R']),
}

if __name__ == '__main__':
    T = lambda x: 'T' if x else 'F'
    print('P Q R | Q->P  P->~Q  QvR | KB')
    for vals in product([False, True], repeat=3):
        m = dict(zip(symbols, vals))
        s = [k(m) for k in KB]
        print(' '.join(T(v) for v in vals), '|', ' '.join(f'{T(x):^5}' for x in s), '|', T(kb_true(m)))
    print()
    for name, q in queries.items():
        print(f'KB entails {name}?', tt_entails(q))
