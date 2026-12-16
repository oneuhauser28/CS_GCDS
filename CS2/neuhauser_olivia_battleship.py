import random
import time

#no global variables

def init_board(board):
    '''
    Function which fills every cell in a 5x5 board with "empty"
    Args:
        board(list): list representing the game board
    Return/Print:
        None
    Raises:
        None
    '''
    size = len(board)

    for row in range(size):
        for col in range(size): 
            board[row][col] = "empty"                                       #all cells in the board are labeled as "empty"

def print_board(board, reveal_dots):
    '''
    Function which builds the board by determining for each individual cell whether it has been classified as a "hit", a "miss", a "dot", or none. Then it assigns emojis to fill the cells respectively
    Args:
        board(list): list representing the game board
        reveal_dots(bool): True to show unhit dots with target emojis, False to hide them as water
    Return/Print:
        Prints the formatted board with row and column numbers
    Raises:
        None
    '''
    size = len(board)                                                       #get the number of rows/columns in the square board
    print("\n    1   2   3   4   5")                                        #top numbers on the board for formatting/visuals

    for row in range(size):                                             
        line = str(row + 1) + " "                                           #start the row string with 1-based row labels     

        for col in range(size): 
            cell = board [row][col]                                         #retrieve status stored in each individual cell
            
            if cell == "hit":
                line += " 🔥 "
            elif cell == "miss":
                line += " 🌊 "
            elif cell == "dot" and reveal_dots:                             #if reveal_dots returns True, show the targets
                line += " 🎯 "  
            else:
                line += " 💧 "
        print(line)
    print()


def get_dot_coordinate(row_or_column, size):
    '''
    Function which asks for a row or column number (1-5) until a valid number is entered
    Args:
        row_or_column(str): The word "row" or "column" used in the prompt
        size(int): the size of the board
    Return/Print:
        Returns the coordinate indexed
    Raises:
        None
    '''
    while True:
        try:
            coordinate = int(input(f"Enter {row_or_column} (1-5): "))

            if 1 <= coordinate <= size:                                            #if it falls within the valid board boundaries
                return coordinate - 1                                              #return the coordinate with a 0-based index
            print('Please enter a number between 1 and 5')
        except ValueError:
            print("Please enter numbers only.")
            continue


def get_dot(bot_or_player, size):
    '''
    Function which gets a row, column coordinate either randomly for a bot or by prompting the user
    Args:
        bot_or_player(str): "bot" generates random coordinates, "player" prompts user
        size(int): the size of the board
    Return/Print:
        Returns coordinate (row, col) as integers
    Raises:
        None
    '''
    if bot_or_player == 'bot':
        row = random.randint(0, size-1)                                 #random 0-based row index
        col = random.randint(0, size-1)                                 #random 0-based column index
    else:
        row = get_dot_coordinate('row', size)                           #ask for valid row coordinate
        col = get_dot_coordinate('column', size)                        #ask for valid column coordinate
    return row, col


def place_dots(board, num_dots, bot_or_player):
    '''
    Function which places dots on empty cells, chosen by the bot or by the player
    Args:
        board(list): the board to place dots on
        num_dots(int): number of dots available to place
        bot_or_player(str): "bot" picks random cells, "player" asks for coordinates
    Return/Print:
        Prints a message if the user has selected a cell that is already filled
    Raises:
        None
    '''
    size = len(board)                                                   #dimension of the square board
    placed = 0                                                          #track how many dots have been placed

    while placed < num_dots:
        row, col = get_dot(bot_or_player, size)
        
        if board[row][col] == "empty":                                  #check if the chosen cell is unoccupied
            board[row][col] = "dot"
            placed += 1
        elif bot_or_player == "player":                                 #if spot is occupied and a human is playing, print an error message
            print("You already put a dot there. Try again.")


def get_shot(board, bot_or_player):
    '''
    Function which gets a shot from the bot or the player, and keeps asking until the cell selected is available
    Args:
        board(list): the board being shot at
        bot_or_player(str): "bot" picks rando cells, "player" asks for coordinates
    Return/Print:
        Returns the row and column of the shot, prints a warning if a player repeats a shot
    Raises:
        None
    '''

    size = len(board)

    while True:
        row, col = get_dot(bot_or_player, size)

        if board[row][col] == "empty" or board[row][col] == "dot":
            return row, col
        if bot_or_player == "player":
            print("You've already shot there. Try again.")


def fire_shot(board, row, col):
    '''
    Function which updates a cell to "hit" if it contains a dot, or "miss" otherwise
    Args:
        board(list): the board being fired at
        row(int): the row index of the shot
        col(int): the column index of the shot
    Return/Print:
        Returns True if dot was a hint, else False
    Raises:
        None
    '''
    if board[row][col] == "dot":
        board[row][col] = "hit"
        return True

    board[row][col] = "miss"
    return False


def report_result(result):
    '''
    Function to report the result of the user's move on the opponent's board
    Args:
        result(bool): True/False depending on whether or not the user has hit a dot
    Return/Print:
        Prints a HIT or MISS message to the console
    Raises:
        None
    '''
    if result: 
        print("HIT! You have wrecked a ship on your enemy's sea!")

    else: 
        print("MISS! Your enemy remains at large.")


def count_dots_left(board):
    '''
    Function which counts the number of dots still undiscovered by the user
    Args:
        board(list): either game board, the user's or the opponents
    Return/Print:
        count(int): final count of undiscovered dots
    Raises:
        None
    '''
    count = 0

    for row in board:
        for cell in row: 
            if cell == "dot":
                count += 1
    return count


def print_status(turns_left, dots_left):
    '''
    Function which displays the number of turns left and dots still undiscovered
    Args:
        turns_left(int): how many turns the player has left
        dots_left(int): how many dotsa re still undiscovered
    Return/Print:
        Prints the remaining dots and turns to the console
    Raises:
        None
    '''
    print(f"Turns left: {turns_left} | Dots left: {dots_left}")

def is_game_over(turns_left, dots_left):
    '''
    Function which returns true if there are either no turns left for either player or all dots have been found
    Args:
        turns_left(int): number of turns left
        dots_left(int): number of dots undiscovered on the board
    Return/Print:
        Returns True if the game has ended, otherwise False
    Raises:
        None
    '''
    return dots_left == 0 or turns_left == 0

def get_mode():
    '''
    Function which asks whether to play against the bot or a human, repeating until 1 or 2 is entered
    Args:
        None
    Return/Print:
        Returns 1 for the bot or 2 for a human
    Raises:
        None
    '''
    while True: 
            choice = input("Would you like to play against a bot (1) or a human (2)?: ")

            if choice == "1" or choice == "2":
                return int(choice)
            print("Please enter 1 for bot or 2 for human.")

def take_turn(board, view, own_view, name, turns_left, dots_left):
    '''
    Function which runs one player's turn against the other player's board.
    Args: 
        board(list): the opponent's real board
        view(list): the opponent's board as the shooter sees it, dots hidden
        own_view(list): the shooter's own board as the opponent sees it, dots hidden
        name(str): the name of the player who is shooting
        turns_left(int): turns the shooting player has left
        dots_left(int): dots still hidden on the opponent's board
    Return/Print:
        Returns the number of dots left on the opponent's board after the player's move
    Raises:
        None
    '''

    print(f"{name}'s turn. ")
    print("Your board (with your opponent's shots): ") 
    print_board(own_view, False)                                        #display current player's board including hits and misses
    print("Your opponent's board: ")
    print_board(view, False)                                            #display opponent's board with only player's shots (hits or misses) visible, but no targets
    print_status(turns_left, dots_left)
    row, col = get_shot(view, "player")                                 #prompt player for valid shot coordinates
    result = fire_shot(board, row, col)                                 #check if shot hits or misses on opponent's real board
    view[row][col] = board[row][col]                                    #sync the player's view with the result of their shot
    report_result(result)
    print_board(view, False)
    time.sleep(3)

    return count_dots_left(board)

def choose_dots(board, num_dots):
    '''
    Function which prints the board before each dot is placed so the player can see their choices and pick where to put the next dot
    Args:
        board(list): the player's own board
        num_dots(int): how many dots the player places
    Return/Print:
        Prints placement prompts and the updated board after each dot
    Raises:
        None
    '''
    for dot in range(num_dots):
        print(f"Place dot {dot + 1} of {num_dots}: ")
        print_board(board, True)                                    #display board with existing shots revealed
        place_dots(board, 1, "player")                              #prompt the player to place a single dot on an empty cell


def play_vs_bot(size, num_dots, turns_left):
    '''
    Function which runs the game against a bot. The player and the bot each hide dots on their own board, then take turns shooting at each other
    Args:
        size(int): the size of the board
        num_dots(int): how many dots each side hides
        turns_left(int): how many turns each side has
    Return/Print:
        Prints game process, boards, and final outcome
    Raises:
        None

    '''
    bot_turns_left = turns_left
    dots_left = num_dots                                           #track how many of the player's dots remain unhit
    bot_dots_left = num_dots
    player_board = [["empty"] * size for _ in range(size)]         #the player's own board, dots visible to the player
    bot_board = [["empty"] * size for _ in range(size)]            #the player's board as the bot sees it, dots hidden
    player_view = [["empty"] * size for _ in range(size)]          #the bot's own board, dots hidden to the player
    bot_view = [["empty"] * size for _ in range(size)]             #the bot's board as the player sees it, dots hidden

    init_board(player_board)                                       #reset all cells to empty
    init_board(bot_board)                                          
    init_board(player_view)
    init_board(bot_view)

    print(f"Hide your {num_dots} dots on your board. ")
    choose_dots(player_board, num_dots)                            #let player interactively place dots
    place_dots(bot_board, num_dots, "bot")                         #randomly place the bot's dots

    while not (is_game_over(turns_left, bot_dots_left) or is_game_over(bot_turns_left, dots_left)):
        print("Your board: ")
        print_board(player_board, True)
        print("Bot's board: ")
        print_board(bot_view, False)
        print_status(turns_left, bot_dots_left)

        row, col = get_shot(bot_view, "player")                    #player shoots at the bot's board
        result = fire_shot(bot_board, row, col)                    #check if the shot hit a dot
        bot_view[row][col] = bot_board[row][col]                   #update player's view of the bot's board
        report_result(result)
        print_board(bot_view, False)
        time.sleep(3)
        turns_left -= 1
        bot_dots_left = count_dots_left(bot_board)

        if bot_dots_left > 0:                                      #bot shoots at player's board, picking only from what it can see
            row, col = get_shot(player_view, "bot")
            result = fire_shot(player_board, row, col)
            player_view[row][col] = player_board[row][col]
            print(f"The bot fired at row {row + 1}, column {col +1}. ")

            if result: 
                print("The bot hit one of your dots! ")
            else:
                print("The bot missed. You're safe...for now.")
            print("Your board: ")
            print_board(player_board, True)
            time.sleep(2)
            bot_turns_left -= 1
            dots_left = count_dots_left(player_board)

    print("Bot's board: ")
    print_board(bot_board, True)

    if bot_dots_left == 0:
        print("You win! You found every dot!")
    elif dots_left == 0:
        print("The bot wins! It found every one of your dots!")
    else:
        print("Out of turns. It's a tie!")

def play_vs_human(size, num_dots, turns):
    '''
    Function which runs the two player game. Each player hides dots on their own board, then they take turns shooting at each other's boards
    Args:
        size(int): the size of the board
        num_dots(int): how many dots each player hides
        turns(int): how many turns each player has
    Return/Print:
        Prints setup prompts, new lines to clear the screen, turn boards, and the final outcome
    Raises:
        None
    '''

    turns_left1 = turns                                                 #initialize remaining dots
    turns_left2 = turns
    dots_left1 = num_dots                                               #track remaining unhit dots
    dots_left2 = num_dots
    board1 = [["empty"] * size for _ in range(size)]                    #Player 1's real board, dots only visible to Player 1
    board2 = [["empty"] * size for _ in range(size)]                    #Player 1's board as Player 2 sees it, dots hidden
    view1 = [["empty"] * size for _ in range(size)]                     #Player 2's real board, dots only visible to Player 2
    view2 = [["empty"] * size for _ in range(size)]                     #Player 2's board as Player 1 sees it, dots hidden

    init_board(board1)                                                  #reset all cells to "empty"
    init_board(board2)
    init_board(view1)
    init_board(view2)

    print(f"Player 1, hide your {num_dots} dots. PLayer 2, look away! Or else!")
    choose_dots(board1, num_dots)                                       #prompt player 1 to interactively place their dots
    print_board(board1, True)
    input("Press Enter to hide your board and pass to Player 2: ")
    print("\n" * 50)                                                    #clear display with new lines

    print(f"Player 2, hide your {num_dots} dots. Player 1, look away! Or else!")
    choose_dots(board2, num_dots)                                       
    print_board(board2, True)
    input("Press Enter to hid your board and start the game...")
    print("\n" * 50)

    while not (is_game_over(turns_left1, dots_left2) or is_game_over(turns_left2, dots_left1)):
        dots_left2 = take_turn(board2, view2, view1, "Player 1", turns_left1, dots_left2)   #run player 1's turn and update player 2's remaining dots
        turns_left1 -= 1

        if dots_left2 > 0:
            dots_left1 = take_turn(board1, view1, view2, "Player 2", turns_left2, dots_left1)
            turns_left2 -= 1

    print("Player 1's board:")
    print_board(board1, True)
    print("Player 2's board:")
    print_board(board2, True)

    if dots_left2 == 0:
        print("Player 1 wins! They found every dot!")
    elif dots_left1 == 0:
        print("PLayer 2 wins! They found every dot!")
    else:
        print("Out of turns. It's a tie!")


def main():
    size = 5                                                        #set the dimensions of the game board
    num_dots = 4                                                    #set the number of dots each player hides on their board
    turns_left = 15                                                 #set the maximum number of turns allowed per player
    mode = get_mode()                                               #prompt the user to choose single player against a bot or two-player against another person

    if mode == 1:                                                   #if they select single player
        play_vs_bot(size, num_dots, turns_left)                     #run the game against a bot
    else:                                                           #if they select two-player    
        play_vs_human(size, num_dots, turns_left)                   #run the game with two people



main()
