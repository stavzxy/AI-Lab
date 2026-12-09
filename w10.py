# Week 10: Alpha-beta pruning
# Tree as nested lists: root (MAX) -> MIN -> MAX -> leaves.
INF = float('inf')

def max_value(node, alpha, beta, path):
    if not isinstance(node, list):
        return node                                   # leaf
    v = -INF
    for i, child in enumerate(node):
        v = max(v, min_value(child, alpha, beta, path + [i]))
        if v >= beta:                                 # beta cut-off
            if node[i + 1:]:
                print(f'MAX node {path}: v={v} >= beta={beta}, pruned {node[i + 1:]}')
            return v
        alpha = max(alpha, v)
    print(f'MAX node {path}: value={v}  alpha={alpha} beta={beta}')
    return v

def min_value(node, alpha, beta, path):
    if not isinstance(node, list):
        return node
    v = INF
    for i, child in enumerate(node):
        v = min(v, max_value(child, alpha, beta, path + [i]))
        if v <= alpha:                                # alpha cut-off
            if node[i + 1:]:
                print(f'MIN node {path}: v={v} <= alpha={alpha}, pruned {node[i + 1:]}')
            return v
        beta = min(beta, v)
    print(f'MIN node {path}: value={v}  alpha={alpha} beta={beta}')
    return v

if __name__ == '__main__':
    tree = [[[10, 9], [14, 18]],
            [[5, 4], [50, 3]]]
    root = max_value(tree, -INF, INF, [])
    print('Root value:', root)
