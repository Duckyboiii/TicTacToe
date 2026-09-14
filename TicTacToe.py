#Tic-Tac-Toe

# Board is a 3x3 2D array
# Player will be able to input a number from 1-9 to place their marker
# Need to detect a win by checking the rows, columns and diagonals to see if all 3 markers match
# Each space in the board will be either [X] / [O] / [ ]

# First version will be 2 player
# Second version will have a computer to play against
# Third version will have a graphical interface (tkinter)

GameBoard = [["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"]]
InfoBoard = [["[1]", "[2]", "[3]"], ["[4]", "[5]", "[6]"], ["[7]", "[8]", "[9]"]]

#If XO is odd then it is Crosses (X) turn, otherwise it is Nought's turn (O)

GamePlaying = True
turn = 0
XO = 0

print (InfoBoard[0])
print (InfoBoard[1])
print (InfoBoard[2])
print ("")
print (GameBoard[0])
print (GameBoard[1])
print (GameBoard[2])
print ("")
print ("Crosses start.")

#tilePlacer() is a function that will replace the selected empty space with the symbol that is currently playing

def tilePlacer(symbol):

    correctPlacement = False
    space = int(input("Where would you like to play? (" + symbol + ") "))

    while not correctPlacement :
        
        row = int((space + 2) / 3 - 1)
        column = (space - 1) % 3 

        if space > 9 or space < 1:
            space = int(input("Not a number between 1-9, try again: "))

        elif GameBoard[row][column] == "[ ]":
            GameBoard[row][column] = GameBoard[row][column].replace(" ", symbol)
            correctPlacement = True

        else:
            space = int(input("Not an empty space, try again: "))
    
def winCheck():
    #win is determined by keeping a count, if it gets to 3 then crosses win, if it gets to -3 then noughts win, otherwise it goes to the next row/column
    #Function returns 1 for crosses win, and -1 for noughts win

    #check rows for wins
    for i in range(3):
        
        count = 0

        for j in range(3):
            if GameBoard[i][j] == "[X]":
                count += 1
            elif GameBoard[i][j] == "[O]":
                count -= 1
            else:
                pass

        if count == 3:
            return 1
        elif count == -3:
            return -1

    #check columns for wins

    for i in range(3):

        count = 0 

        for j in range(3):
            if GameBoard[j][i] == "[X]":
                count += 1
            elif GameBoard[j][i] == "[O]":
                count -= 1
            else:
                pass

        if count == 3:
            return 1
        elif count == -3:
            return -1

    #check diagonals for wins (split into \ and / separately)
    #\
    count = 0 
    for i in range(3):
        if GameBoard[i][i] == "[X]":
            count += 1
        elif GameBoard[i][i] == "[O]":
            count -= 1
        else:
            pass

    if count == 3:
        return 1
    elif count == -3:
        return -1

    #/
    count = 0

    for i in range(3):
        if GameBoard[i][2-i] == "[X]":
            count += 1
        elif GameBoard[i][2-i] == "[O]":
            count -= 1
        else:
            pass

    if count == 3:
        return 1
    elif count == -3:
        return -1

    return 0
            


while GamePlaying:

    turn += 1
    XO += 1

    if XO % 2 == 1:
        symbol = "X"
    else:
        symbol = "O"

    tilePlacer(symbol)

    print (GameBoard[0])
    print (GameBoard[1])
    print (GameBoard[2])

    winLose = winCheck()

    if winLose == 1:
        print("Crosses win!")
        GamePlaying = False

    elif winLose == -1:
        print("Noughts win!")
        GamePlaying = False

    elif turn == 9:
        print ("Draw!")
        GamePlaying = False
