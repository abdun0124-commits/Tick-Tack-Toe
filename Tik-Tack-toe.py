def print_board(board):
    for i, row in enumerate(board):
        row_str = " | ".join(value if value != "" else " " for value in row)
        print(row_str)
        if i != len(board) - 1:
            print("-" * (len(row) * 4 - 3))  # dynamic separator


def get_move(turn, board):
    while True:
        try:
            row = int(input("Enter the row (1-3): "))
            col = int(input("Enter the col (1-3): "))
        except ValueError:
            print("Please enter numbers only!")
            continue

        if row < 1 or row > len(board):
            print("Invalid row, try again.")
        elif col < 1 or col > len(board[row - 1]):
            print("Invalid column, try again.")
        elif board[row - 1][col - 1] != "":
            print("Invalid move, already taken.")
        else:
            board[row - 1][col - 1] = turn
            break


def check_winner(board):
    # Rows
    for row in board:
        if row[0] == row[1] == row[2] != "":
            return row[0]
    # Columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != "":
            return board[0][col]
    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    return None


def is_full(board):
    return all(cell != "" for row in board for cell in row)


# Game loop
board = [["", "", ""],
         ["", "", ""],
         ["", "", ""]]

turn = "X"
while True:
    print_board(board)
    get_move(turn, board)

    winner = check_winner(board)
    if winner:
        print_board(board)
        print(f"Player {winner} wins! 🎉")
        break
    elif is_full(board):
        print_board(board)
        print("It's a draw! 🤝")
        break

    # Switch turns
    turn = "O" if turn == "X" else "X"
