import random

board = ['-', '-', '-',
         '-', '-', '-',
         '-', '-', '-']
currentPlayer = "X"
winner = None
gameRunning = True
mode = None  #for the game mode

#print board

def printBoard(board):
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("---------")
    print(board[6] + " | " + board[7] + " | " + board[8])

def playerInput(board):
    inp = int(input(f"Player {currentPlayer}, enter a number 1-9: "))
    if inp >= 1 and inp <= 9 and board[inp-1] == "-":
        board[inp-1] = currentPlayer
    else:
        print("Invalid move! Try again.")

#check win tie loop
def checkHorizontal(board):
    global winner
    if board[0] == board[1] == board[2] and board[1] != "-":
        winner = board[0]
        return True
    elif board[3] == board[4] == board[5] and board[3] != "-":
        winner = board[3]
        return True
    elif board[6] == board[7] == board[8] and board[6] != "-":
        winner = board[6]
        return True

def checkRow(board):
    global winner
    if board[0] == board[3] == board[6] and board[0] != "-":
        winner = board[0]
        return True
    elif board[1] == board[4] == board[7] and board[1] != "-":
        winner = board[1]
        return True
    elif board[2] == board[5] == board[8] and board[2] != "-":
        winner = board[2]
        return True

def checkDiagonal(board):
    global winner
    if board[0] == board[4] == board[8] and board[0] != "-":
        winner = board[0]
        return True
    elif board[2] == board[4] == board[6] and board[2] != "-":
        winner = board[2]
        return True

def checkTie(board):
    global gameRunning
    if "-" not in board:
        printBoard(board)
        print("It's a tie!")
        gameRunning = False
        return True
    return False

def checkWinner():
    global gameRunning
    if checkDiagonal(board) or checkHorizontal(board) or checkRow(board):
        printBoard(board)
        print(f"The winner is {winner}!")
        gameRunning = False
        return True
    return False

def switchPlayer():
    global currentPlayer
    currentPlayer = "O" if currentPlayer == "X" else "X"

def ia(board):
    while currentPlayer == "O":
        position = random.randint(0, 8)
        if board[position] == "-":
            board[position] = "O"
            switchPlayer()
            break

#Choose game mode
def chooseMode():
    global mode
    print("=== TIC TAC TOE ===")
    print("1 - Player vs Player")
    print("2 - Player vs Computer")
    while True:
        choice = input("Choose mode (1 or 2): ")
        if choice == "1":
            mode = "pvp"
            break
        elif choice == "2":
            mode = "pve"
            break
        else:
            print("Invalid choice. Try again.")

chooseMode()

#check win tie loop
while gameRunning:
    printBoard(board)
    playerInput(board)

    if checkWinner() or checkTie(board):
        break

    switchPlayer()

    if mode == "pve" and currentPlayer == "O":
        ia(board)
        if checkWinner() or checkTie(board):
            break
