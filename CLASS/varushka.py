board = ['1', '2', '3',
         '4', '5', '6',
         '7', '8', '9']

def display_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

turn = "X"

for i in range(9):

    display_board()

    position = int(input("Enter position (1-9): "))

    if board[position - 1].isdigit():

        board[position - 1] = turn

        if turn == "X":
            turn = "O"
        else:
            turn = "X"

    else:
        print("That position is already occupied!")


