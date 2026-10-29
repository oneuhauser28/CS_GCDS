import random


def display_board(board):
    '''
    DOCUMENTATION
    '''
    print("   1   2   3")
    print(f"1 {board[0][0]}|{board[0][1]}|{board[0][2]}")
    print(f"2 {board[1][0]}|{board[1][1]}|{board[1][2]}")
    print(f"3 {board[2][0]}|{board[2][1]}|{board[2][2]}")


def get_number(prompt):
    '''
    DOCUMENTATION
    '''
    while True:
        text = input(prompt).strip()
        try:
            num = int(text)
        except ValueError:
            print(f"'{num}' is not a whole number. Please enter 1, 2, or 3.")
            continue

        if 1 <= num <= 3:
            return num
        
        print(f"{num} is out of range. Please enter 1, 2, or 3.")


def get_move(board, player):
    '''
    DOCUMENTATION
    '''
    while True:
        print(f"Player {player}, it's your turn.")
        row = get_number("  Enter row (1-3): ")-1
        col = get_number("  Enter column (1-3): ")-1

        if board[row][col] != "___":
            print(f"  Cell (row {row}, column {col}) is already taken. Pick another.\n")
            continue
        board[row][col] = (f" {player} ")
        return board

def get_robot_move(board, player, mode):
    '''
    DOUMENTATION
    '''
    if player == "O":
        opponent = "X"

    else:
        opponent = "O"

    empty_cells = []
    for row in range(3):
        for col in range(3):
            if board[row][col] == "___":
                empty_cells.append((row, col))

    chosen = None

    if mode == "hard":
        for mark in (player, opponent):
            for row, col in empty_cells:
                board[row][col] = (f" {mark} ")
                wins = check_winner(board)
                board[row][col] = "___"
                if wins: 
                    chosen = (row, col)
                    break
            if chosen: 
                break

    if chosen is None: 
        chosen = random.choice(empty_cells)

    row, col = chosen
    print(f"Robot {player} chooses row {row + 1}, column {col + 1}.")
    board[row][col] = (f" {player} ")
    return board


def check_winner(board):
    '''
    DOCUMENTATION
    '''
    for row in range(3):
        if board[row][0] != "___" and board[row][0] == board[row][1] == board[row][2]:
            return True
    for col in range(3):
        if board[0][col] != "___" and board[0][col] == board[1][col] == board[2][col]:
            return True

    if board[0][0] != "___" and board[0][0] == board[1][1] == board[2][2]:
        return True
    if board[0][2] != "___" and board[0][2] == board[1][1] == board[2][0]:
        return True
    return False


def is_full(board):
    '''
    DOCUMENTATION
    '''
    for row in board:
        for cell in row:
            if cell == "___":
                return False
    return True


def play_game(board, player, mode):
    '''
    DOCUMENTATION
    '''
    print()
    display_board(board)
    print()

    if player == "O" and mode != "human":
        board = get_robot_move(board, player, mode)

    else:
        board = get_move(board, player)

    winner = check_winner(board)

    if winner:
        print()
        display_board(board)
        print(f"\nPlayer {player} wins!")
        return True

    if is_full(board):
        print()
        display_board(board)
        print("\nIt's a draw!")
        return True
    
    return False

def ask_mode():
    '''
    DOCUMENTATION
    '''
    while True: 
        print("Choose an opponent: ")
        print(" 1. Human")
        print(" 2. Robot (easy mode...you scared?)")
        print(" 3. Robot (hard mode...now we're talking)")
        answer = input("Enter 1, 2, or 3: ").strip()

        if answer == "1":
            return "human"

        elif answer == "2":
            return "easy"

        elif answer == "3":
            return "hard"

        else:
            print("Please type 1, 2, or 3. \n")

 
def ask_play_again():
    '''
    DOCUMENTATION
    '''
    while True:
        answer = input("\nPlay again? (y/n): ").strip().lower()

        if answer == "y":
            return True
        elif answer == "n":
            return False
        print("Please type y or n.")
 
 
def main():
    
    print("=== Tic-Tac-Toe ===")
    mode = ask_mode()

    while True:
        board =[
            ["___", "___", "___"],
            ["___", "___", "___"],
            ["___", "___", "___"]
            ]

        while True: 
            result = play_game(board, "X", mode)

            if result:
                break

            result = play_game(board, "O", mode)

            if result:
                break

        if not ask_play_again():
            print("Thanks for playing!")
            break
            
main()


