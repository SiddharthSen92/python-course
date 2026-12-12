import random

board = ['1','2','3','4','5','6','7','8','9']

def display_board():
    print(board[0], '|', board[1], '|', board[2])
    print('--+---+--')
    print(board[3], '|', board[4], '|', board[5])
    print('--+---+--')
    print(board[6], '|', board[7], '|', board[8])

winning_combinations = [
    (0,1,2), (3,4,5), (6,7,8),
    (0,3,6), (1,4,7), (2,5,8),
    (0,4,8), (2,4,6)
]

def check_win(symbol):
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == symbol:
            return True
    return False



def player_move():
    while True:
        move = int(input('Choose position (1-9): '))
        if board[move-1].isdigit():
            board[move-1] = 'X'
            break
        print('Invalid or occupied position!')




def computer_move():
    empty = []
    for i in range(9):
        if board[i].isdigit():
            empty.append(i)

    move = random.choice(empty)
    board[move] = 'O'
    print('Computer chose:', move + 1)



def play_game():
    for turn in range(9):
        display_board()
        if turn % 2 == 0:
            player_move()
            symbol = 'X'
        else:
            computer_move(); symbol = 'O'
        if check_win(symbol):
            display_board()
            print(symbol, 'WINS!')
            return
    display_board(); print("IT'S A DRAW!")

play_game()
