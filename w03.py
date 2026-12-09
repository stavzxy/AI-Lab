# Week 3: A* search on the 8-puzzle (misplaced tiles and Manhattan distance)
import heapq
from itertools import count

START = (2,8,3, 1,6,4, 7,0,5)
GOAL  = (1,2,3, 8,0,4, 7,6,5)
MOVES = {'Up': (-1,0), 'Down': (1,0), 'Left': (0,-1), 'Right': (0,1)}

def neighbours(state):
    z = state.index(0)
    r, c = divmod(z, 3)
    for move, (dr, dc) in MOVES.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            n = list(state)
            n[z], n[nr*3 + nc] = n[nr*3 + nc], n[z]
            yield move, tuple(n)

def misplaced(s):
    return sum(1 for i in range(9) if s[i] != 0 and s[i] != GOAL[i])

def manhattan(s):
    d = 0
    for i, t in enumerate(s):
        if t:
            g = GOAL.index(t)
            d += abs(i // 3 - g // 3) + abs(i % 3 - g % 3)
    return d

def show(s):
    return '/'.join(''.join(str(t) if t else '_' for t in s[i:i+3]) for i in (0, 3, 6))

def astar(h):
    tie = count()                                   # breaks ties by insertion order
    open_list = [(h(START), next(tie), 0, START)]   # (f, tie, g, state)
    parent, best_g = {START: None}, {START: 0}
    while open_list:
        f, _, g, s = heapq.heappop(open_list)
        if g > best_g[s]:
            continue                                # stale entry
        print(f'expand {show(s)}  g={g} h={h(s)} f={f}')
        if s == GOAL:
            moves = []
            while parent[s]:
                s, m = parent[s]
                moves.append(m)
            return moves[::-1]
        for m, n in neighbours(s):
            ng = g + 1
            if n not in best_g or ng < best_g[n]:
                best_g[n] = ng
                parent[n] = (s, m)
                heapq.heappush(open_list, (ng + h(n), next(tie), ng, n))
    return None

if __name__ == '__main__':
    for name, h in (('misplaced tiles', misplaced), ('Manhattan distance', manhattan)):
        print(f'\n--- A* with {name} ---')
        path = astar(h)
        print('path:', path, 'cost =', len(path))
