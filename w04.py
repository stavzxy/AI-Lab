# Week 4: Hill climbing for 4-queens (swap neighbours, cost = attacking pairs)
import random

def cost(state):                    # state[c] = row of the queen in column c
    n = len(state)
    return sum(1 for i in range(n) for j in range(i + 1, n)
               if state[i] == state[j] or abs(state[i] - state[j]) == j - i)

def neighbours(state):              # swap the rows of two queens
    for i in range(len(state)):
        for j in range(i + 1, len(state)):
            nb = state[:]
            nb[i], nb[j] = nb[j], nb[i]
            yield (i, j), nb

def hill_climbing(state):
    print('start', state, 'cost', cost(state))
    while True:
        nbs = list(neighbours(state))
        for swap, nb in nbs:
            print(f'  swap{swap} -> {nb} cost={cost(nb)}')
        _, best = min(nbs, key=lambda x: cost(x[1]))      # first minimum wins ties
        if cost(best) >= cost(state):
            return state                                  # goal or local minimum
        state = best
        print('move to', state, 'cost', cost(state))

if __name__ == '__main__':
    n = 4
    while True:
        result = hill_climbing(random.sample(range(n), n))
        if cost(result) == 0:
            break
        print('stuck at a local minimum, restarting\n')
    print('\nsolution:', result)
    for r in range(n):
        print(' '.join('Q' if result[c] == r else '.' for c in range(n)))
