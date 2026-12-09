# Week 5: Simulated annealing for 8-queens
import math
import random

def cost(state):                    # state[c] = row of the queen in column c
    n = len(state)
    return sum(1 for i in range(n) for j in range(i + 1, n)
               if state[i] == state[j] or abs(state[i] - state[j]) == j - i)

def simulated_annealing(n=8, T=5.0, cooling=0.999, T_min=1e-3):
    current = [random.randrange(n) for _ in range(n)]
    while T > T_min and cost(current) > 0:
        nxt = current[:]
        nxt[random.randrange(n)] = random.randrange(n)     # random neighbour
        dE = cost(current) - cost(nxt)                     # > 0 means better
        if dE > 0 or random.random() < math.exp(dE / T):
            current = nxt
        T *= cooling
    return current

if __name__ == '__main__':
    attempts = 0
    while True:
        attempts += 1
        result = simulated_annealing()
        if cost(result) == 0:
            break
    print('attempts:', attempts)
    print('solution:', result)
    for r in range(8):
        print(' '.join('Q' if result[c] == r else '.' for c in range(8)))
