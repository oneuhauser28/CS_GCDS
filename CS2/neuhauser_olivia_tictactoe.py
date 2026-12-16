'''
┌───────────────────────────────────────────────────────────────────────────┐
│                            Tic-Tac-Toe                                    │
├───────────────────────────────────────────────────────────────────────────┤
│ Name: Olivia Neuhauser                                                    │
| Course: CS2                                                               |
│                                                                           │
│ Description: A Tic-Tac-Toe game for a 3x3 board. The user picks an        |      
| opponent: another human, an easy robot (random moves), or a hard robot.   |    
| Bugs: In robot modes the robot can only play O (the human is always X)    |
└───────────────────────────────────────────────────────────────────────────┘
'''

import random

def display_board(board):
    '''
    Function to display the game board, with numbered rows and columns
    Args:
        board(list): 3x3 list of lists holding the game board
    Return/Print:
        Prints the board to the screen
    Raises: 
        None
    '''
    print("   1   2   3")
    print(f"1 {board[0][0]}|{board[0][1]}|{board[0][2]}")
    print(f"2 {board[1][0]}|{board[1][1]}|{board[1][2]}")
    print(f"3 {board[2][0]}|{board[2][1]}|{board[2][2]}")


def get_number(prompt):
    '''
    Function which prompts user for a whole number from 1 to 3 and keeps asking until a valid number is entered
    Args:
        prompt(str): message shown to the user when asking for input
    Return/Print:
        Returns the number entered (int, 1-3)
        Prints an error message if the input is not a whole number or is out of range
    Raises:
        None

    '''
    while True:
        text = input(prompt).strip()
        try:
            num = int(text)
        except ValueError:                                                          #int() fails if the input is not a whole number
            print(f"'{text}' is not a whole number. Please enter 1, 2, or 3.")
            continue

        if 1 <= num <= 3:                                                           #valid row/column numbers on a 3x3 board
            return num
        
        print(f"{num} is out of range. Please enter 1, 2, or 3.")


def get_move(board, player):
    '''
    Function which asks a human player for a row and column, places their mark on the baord, and re-prompts if chosen cell is taken
    Args:
        board(list): 3x3 list of lists holding the game board
        player(str): the player's mark, 'X' or 'O'
    Return/Print:
        Returns the board with the player's mark added
        Prints whose turn it is, and a message if the cell is taken
    Raises: 
        None
    '''
    while True:
        print(f"Player {player}, it's your turn.")
        row = get_number("  Enter row (1-3): ")-1                                   #subtract 1 to convert 1-3 into 0-2 index
        col = get_number("  Enter column (1-3): ")-1

        if board[row][col] != "___":                                                #if the cell is not empty
            print(f"  Cell (row {row + 1}, column {col + 1}) is already taken. Pick another.\n")
            continue
        board[row][col] = (f" {player} ")                                           #spaces on either side to keep the cell 3 characters wide
        return board

def get_robot_move(board, player, mode):
    '''
    Function which makes a move for the robot: in easy mode the robot picks a random empty cell, in hard it looks for a game-winning move then blocks the opponent.
    Args: 
        board(list): 3x3 list of lists containing the game board
        player(str): the robot's mark, 'X' or 'O'
        mode(str): difficulty of the robot, "easy" or "hard"
    Return/Print:
        Returns the board with the robot's mark added
        Prints which row and column the robot chose
    Raises:
        IndexError: if the board has no empty cells
    '''
    if player == "O":
        opponent = "X"

    else:
        opponent = "O"

    empty_cells = []    
    for row in range(3):
        for col in range(3):
            if board[row][col] == "___":
                empty_cells.append((row, col))                                      #collects the (row, column) position of every empty cell the robot can use

    chosen = None                                                                   #chosen stays as none unless the hard mode finds a winning/blocking move: chosen is not randomized

    if mode == "hard":
        for mark in (player, opponent):                                             #check robot's mark first, then the opponent
            for row, col in empty_cells:                                            #look at each open cell saved in empty_cells
                board[row][col] = (f" {mark} ")                                     #temporarily place the mark in each open cell
                wins = check_winner(board)                                          #check whether temporary mark makes three in a row
                board[row][col] = "___"                                             #undo the test move
                if wins:                                                            #if the chosen cell would complete a winning set of three
                    chosen = (row, col)                                             #remember it
                    break                                                           
            if chosen:                                                              #a move was found, skip next mark
                break                                                               

    if chosen is None:                                                              #easy mode or hard mode with no available spots to win or block
        chosen = random.choice(empty_cells)                                         #pick any open cell at random

    row, col = chosen                                                               
    print(f"Robot {player} chooses row {row + 1}, column {col + 1}.")
    board[row][col] = (f" {player} ")                                               
    return board                                                                    #updated board


def check_winner(board):
    '''
    Function which checks whether any player has three marks in a row, column, or diagonal
    Args:
        board(list): 3x3 list of lists holding the game board
    Return/Print:
        Returns True if there is a winning line, otherwise False
    Raises:
        None
    '''
    for row in range(3):                                                            #three matching, non-empty cells across
        if board[row][0] != "___" and board[row][0] == board[row][1] == board[row][2]:
            return True
    for col in range(3):                                                            #three matching, non-empty cells going down
        if board[0][col] != "___" and board[0][col] == board[1][col] == board[2][col]:
            return True

    if board[0][0] != "___" and board[0][0] == board[1][1] == board[2][2]:          #top left to bottom right
        return True
    if board[0][2] != "___" and board[0][2] == board[1][1] == board[2][0]:          #top right to bottom left
        return True
    return False


def is_full(board):
    '''
    Function which checks whether every cell on the board is filled
    Args:
        board(list):3x3 list of lists containing the game board
    Return/Print:
        Returns True if no empty cells remain, otherwise False
    Raises:
        None
    '''
    for row in board:
        for cell in row:
            if cell == "___":
                return False
    return True


def play_game(board, player, mode):
    '''
    Function which plays a single turn for one plauer (shows board, gets a human or robot move, then checks for win or draw)
    Args:
        board(list): 3x3 list of lists containing the game board
        player(str): the player whose turn it is, 'X' or 'O'
        mode(str): opponent type, 'human', 'easy', or 'hard'
    Return/Print:
        Return True if the game is over (win or draw), otherwise False
        Prints the board before the move, and the final board plus a win/draw message when the game ends
    Raises:
        None
    '''
    print()
    display_board(board)
    print()

    if player == "O" and mode != "human":                                           #in robot modes the user plays O, otherwise the user is prompted
        board = get_robot_move(board, player, mode)

    else:
        board = get_move(board, player)

    winner = check_winner(board)

    if winner:
        print()
        display_board(board)
        print(f"\nPlayer {player} wins!")
        return True

    if is_full(board):                                                              #a full board with no winner is a draw
        print()
        display_board(board)
        print("\nIt's a draw!")
        return True
    
    return False

def ask_mode():
    '''
    Function which asks the user to choose an opponent (human, easy or hard robot)
    Args:
        None
    Return/Print: 
        Returns the mode as a string: "human", "easy", or "hard"
        Prints the menu and an error message for invalid choices
    Raises:
        None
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
    Function which asks the user whether they want to play another game and re-prompts until they answer y or n
    Args:
        None
    Return/Print:
        Returns True if the user enters "y", False if they enter "n"
        Prints an error message for any other input
    Raises:
        None
    '''
    while True:
        answer = input("\nPlay again? (y/n): ").strip().lower()

        if answer == "y":
            return True
        elif answer == "n":
            return False
        print("Please type y or n.")
 
 
def main():
    '''
    Function which runs the program: asks for an opponent, then plays games until the user chooses to stop
    Args:
        None
    Return/Print: 
        Prints the title, game prompts, the running win count after each game, and a goodbye message
    Raises:
        None
    '''

    X_wins = 0
    O_wins = 0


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
                if check_winner(board):
                    X_wins += 1
                break

            result = play_game(board, "O", mode)

            if result:
                if check_winner(board):
                    O_wins += 1 
                break

        print(f"Score - X wins: {X_wins}, O wins: {O_wins}")

        if not ask_play_again():
            print("Thanks for playing!")
            break
            
main()


