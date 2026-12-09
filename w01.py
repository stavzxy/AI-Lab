# Week 1: (1) Tic-tac-toe with minimax  (2) Vacuum cleaner agent
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(board):
    for a, b, c in LINES:
        if board[a] != ' ' and board[a] == board[b] == board[c]:
            return board[a]
    return None

def minimax(board, is_max):              # X = MAX (computer), O = MIN (human)
    w = winner(board)
    if w == 'X': return 10
    if w == 'O': return -10
    if ' ' not in board: return 0
    scores = []
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X' if is_max else 'O'
            scores.append(minimax(board, not is_max))
            board[i] = ' '
    return max(scores) if is_max else min(scores)

def best_move(board):
    best_score, move = -100, None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = minimax(board, False)
            board[i] = ' '
            if score > best_score:
                best_score, move = score, i
    return move

def show(board):
    for r in range(0, 9, 3):
        print(' | '.join(board[r:r+3]))
        if r < 6:
            print('--+---+--')
    print()

def play_tictactoe():
    board = [' '] * 9
    print('Cells are numbered 0-8, row by row. You are O, computer is X.')
    show(board)
    while True:
        try:
            pos = int(input('Your move O (0-8): '))
        except ValueError:
            continue
        if pos not in range(9) or board[pos] != ' ':
            print('Invalid move')
            continue
        board[pos] = 'O'
        if winner(board) or ' ' not in board:
            break
        board[best_move(board)] = 'X'
        show(board)
        if winner(board) or ' ' not in board:
            break
    show(board)
    w = winner(board)
    print(f'{w} wins!' if w else 'Draw')

def vacuum_agent(location, status):
    """Reflex agent: action chosen from the current percept [location, status]."""
    if status[location] == 'Dirty':
        return 'Suck'
    return 'Right' if location == 'A' else 'Left'

def run_vacuum(location, a, b):
    status = {'A': a, 'B': b}
    cost = 0
    print('start:', location, status)
    while 'Dirty' in status.values():          # goal: both rooms clean
        action = vacuum_agent(location, status)
        if action == 'Suck':
            status[location] = 'Clean'
        elif action == 'Right':
            location = 'B'
        else:
            location = 'A'
        cost += 1
        print(f'{action:5} -> in {location}, {status}')
    print('goal reached, cost =', cost)

if __name__ == '__main__':
    choice = input('1 = Tic-tac-toe, 2 = Vacuum cleaner agent: ').strip()
    if choice == '1':
        play_tictactoe()
    else:
        run_vacuum('A', 'Dirty', 'Dirty')      # change arguments to try the other 7 states
