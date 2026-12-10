
def display(board):
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False


def bot_move(board):
    for player in ["O", "X"]:
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = player

                    if winner(board, player):
                        board[i][j] = "O"
                        return

                    board[i][j] = " "

    for i, j in [(1, 1), (0, 0), (0, 2),
                 (2, 0), (2, 2), (0, 1),
                 (1, 0), (1, 2), (2, 1)]:
        if board[i][j] == " ":
            board[i][j] = "O"
            return


board = [[" " for i in range(3)] for j in range(3)]

while True:
    display(board)

    row = int(input("Enter row (0-2): "))
    col = int(input("Enter column (0-2): "))

    if not (0 <= row < 3 and 0 <= col < 3):
        print("Invalid position!")
        continue

    if board[row][col] != " ":
        print("Position occupied!")
        continue

    board[row][col] = "X"

    if winner(board, "X"):
        display(board)
        print("You win!")
        break

    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        display(board)
        print("Draw!")
        break

    print("AI Bot is thinking...")
    bot_move(board)

    if winner(board, "O"):
        display(board)
        print("AI Bot wins!")
        break

    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        display(board)
        print("Draw!")
        break
