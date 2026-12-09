# Week 2: 8-puzzle with DFS and Iterative Deepening Search (IDS)
GOAL  = (1,2,3, 4,5,6, 7,8,0)           # 0 = blank
START = (1,2,3, 0,4,6, 7,5,8)
MOVES = {'Up': (-1,0), 'Down': (1,0), 'Left': (0,-1), 'Right': (0,1)}  # blank moves

def neighbours(state):
    z = state.index(0)
    r, c = divmod(z, 3)
    for move, (dr, dc) in MOVES.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            n = list(state)
            n[z], n[nr*3 + nc] = n[nr*3 + nc], n[z]
            yield move, tuple(n)

def build_path(parent, s):
    moves = []
    while parent[s]:
        s, m = parent[s]
        moves.append(m)
    return moves[::-1]

def dfs(start):
    stack, parent = [start], {start: None}
    while stack:
        s = stack.pop()
        if s == GOAL:
            return build_path(parent, s)
        for m, n in neighbours(s):
            if n not in parent:
                parent[n] = (s, m)
                stack.append(n)
    return None

def dls(s, limit, path, on_path):
    if s == GOAL:
        return path
    if limit == 0:
        return None
    for m, n in neighbours(s):
        if n not in on_path:                 # avoid cycles on the current path
            on_path.add(n)
            result = dls(n, limit - 1, path + [m], on_path)
            on_path.remove(n)
            if result is not None:
                return result
    return None

def ids(start, max_depth=30):
    for depth in range(max_depth + 1):
        result = dls(start, depth, [], {start})
        print(f'depth limit {depth}:', 'goal found' if result is not None else 'cutoff')
        if result is not None:
            return result
    return None

if __name__ == '__main__':
    p = dfs(START)
    print('DFS path length:', len(p))        # long and not optimal
    p = ids(START)
    print('IDS path:', p, 'cost =', len(p))  # shallowest solution
