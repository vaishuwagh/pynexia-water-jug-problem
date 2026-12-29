# Tic-Tac-Toe AI: Human (X) vs Computer (O)

def show_board(board):
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i + 3]))
        if i < 6:
            print("--+---+--")
    print()


def winner(board, mark):
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    return any(all(board[i] == mark for i in line) for line in lines)


def computer_move(board):
    # First, take a winning move if available.
    for i in range(9):
        if board[i] == str(i + 1):
            board[i] = "O"
            if winner(board, "O"):
                return
            board[i] = str(i + 1)

    # Otherwise block the human's winning move.
    for i in range(9):
        if board[i] == str(i + 1):
            board[i] = "X"
            if winner(board, "X"):
                board[i] = "O"
                return
            board[i] = str(i + 1)

    # Prefer the center, then corners, then any free square.
    for i in [4, 0, 2, 6, 8, 1, 3, 5, 7]:
        if board[i] == str(i + 1):
            board[i] = "O"
            return


def main():
    board = [str(i) for i in range(1, 10)]
    print("Tic-Tac-Toe: You are X; computer is O.")
    show_board(board)

    for turn in range(9):
        if turn % 2 == 0:
            try:
                position = int(input("Choose a square (1-9): ")) - 1
            except ValueError:
                print("Enter a number from 1 to 9.")
                continue
            if position not in range(9) or board[position] in ("X", "O"):
                print("That square is not available. Try again.")
                continue
            board[position] = "X"
        else:
            computer_move(board)
            print("Computer played.")

        show_board(board)
        if winner(board, "X"):
            print("Congratulations! You win.")
            return
        if winner(board, "O"):
            print("Computer wins. Try again!")
            return
        if all(cell in ("X", "O") for cell in board):
            print("It is a draw.")
            return
        # Keep the same player after invalid input.
        if turn % 2 == 0:
            pass


if __name__ == "__main__":
    main()
