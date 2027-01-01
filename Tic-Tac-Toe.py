import random
# Part 1: Create the board
board = ["1", "2", "3",
         "4", "5", "6",
         "7", "8", "9"]

# Computer's first move
board[4] = "X"

winning_combinations = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]

def check_winner(board, symbol):
    for combination in winning_combinations:
        if (board[combination[0]] == symbol and
            board[combination[1]] == symbol and
            board[combination[2]] == symbol):
            return True

    return False

# Part 2: Display the board
print("+-------+-------+-------+")
print("|       |       |       |")
print("|  " + board[0] + "    |  " + board[1] + "    |  " + board[2] + "    |")
print("|       |       |       |")
print("+-------+-------+-------+")
print("|       |       |       |")
print("|  " + board[3] + "    |  " + board[4] + "    |  " + board[5] + "    |")
print("|       |       |       |")
print("+-------+-------+-------+")
print("|       |       |       |")
print("|  " + board[6] + "    |  " + board[7] + "    |  " + board[8] + "    |")
print("|       |       |       |")
print("+-------+-------+-------+")


print(board)
while True:
    print(board)
    move=int(input("Enter your move(1-9):"))

    if board[move - 1] != "X" and board[move - 1] != "O":
        board[move - 1] = "O"
    else:
        print("This position is already occupied!")
        continue

    if check_winner(board, "O"):
        print("You win!")
        break

    empty_positions = []

    for i in range(9):
        if board[i] != "X" and board[i] != "O":
            empty_positions.append(i)

    if len(empty_positions) == 0:
        print("It's a draw!")
        break

    computer_move = random.choice(empty_positions)

    board[computer_move] = "X"

    print("Computer's move:", computer_move + 1)

    if check_winner(board, "X"):
        print("Computer wins!")
        break
    if check_winner(board, "X"):
        print("Computer wins!")
        break

    if all(position == "X" or position == "O" for position in board):
        print("It's a tie!")
        break


