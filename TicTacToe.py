#Tic-Tac-Toe

# Board is a 3x3 2D array
# Player will be able to input a number from 1-9 to place their marker
# Need to detect a win by checking the rows, columns and diagonals to see if all 3 markers match
# Each space in the board will be either [X] / [O] / [ ]

# First version will be 2 player
# Second version will have a computer to play against
# Third version will have a graphical interface (tkinter)

import random

#GameType will define what game of ticTacToe you are playing, 1 is 2 player, 2 is easy, 3 is medium and 4 is hard
gameType = 1

#tilePlacer() is a function that will replace the selected empty space with the symbol that is currently playing

def tilePlacer(symbol):

    correctPlacement = False
    space = int(input("Where would you like to play? (" + symbol + ") "))

    while not correctPlacement :
        
        row = int((space + 2) / 3 - 1)
        column = (space - 1) % 3 

        if space > 9 or space < 1:
            space = int(input("Not a number between 1-9, try again: "))

        elif gameBoard[row][column] == "[ ]":
            gameBoard[row][column] = gameBoard[row][column].replace(" ", symbol)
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
            if gameBoard[i][j] == "[X]":
                count += 1
            elif gameBoard[i][j] == "[O]":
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
            if gameBoard[j][i] == "[X]":
                count += 1
            elif gameBoard[j][i] == "[O]":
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
        if gameBoard[i][i] == "[X]":
            count += 1
        elif gameBoard[i][i] == "[O]":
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
        if gameBoard[i][2-i] == "[X]":
            count += 1
        elif gameBoard[i][2-i] == "[O]":
            count -= 1
        else:
            pass

    if count == 3:
        return 1
    elif count == -3:
        return -1

    return 0
            

def TwoPlayerGame():

    decidingPlayer = True
    turn = 0 
    GamePlaying = True

    while decidingPlayer:
        decision = input("Noughts or Crosses first? (o/x)") 
        if decision == "o":
            XO = 1
            decidingPlayer = False
        elif decision == "x":
            XO = 0
            decidingPlayer = False
        else:
            print("Incorrect input.")


    print (InfoBoard[0])
    print (InfoBoard[1])
    print (InfoBoard[2])
    print ("")
    print (gameBoard[0])
    print (gameBoard[1])
    print (gameBoard[2])
    print ("")
    
    while GamePlaying:

        turn += 1
        XO += 1

        if XO % 2 == 1:
            symbol = "X"
        else:
            symbol = "O"

        tilePlacer(symbol)

        print (gameBoard[0])
        print (gameBoard[1])
        print (gameBoard[2])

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

#One player games will all use the same function for the start, but the different difficulties will have seperate functions for inputting

def OnePlayerGame(difficulty):

    decidingStart = True

#noughts will always go first, playerOrBot will determine who's turn it is (even being player's turn and odd being the computer's), the start of which is decided by coinflip.

    if random.randrange(0,2) == 0:
        coin = "h"
    else:
        coin = "t"

    while decidingStart:

        decision = input("Heads or Tails?(h/t)") 
        if decision == "h" or decision == "t":
            if decision == coin:
                playerOrBot = 0
                decidingStart = False
            else:
                playerOrBot = 1
                decidingStart = False
        else:
            print("Incorrect input.")

#difficulty 2 is easy, difficulty 3 is medium and difficulty 4 is hard

    if difficulty == 2:
        EasyBot(playerOrBot)
    elif difficulty == 3:
        pass
    elif difficulty == 4:
        pass

def EasyBot(startingTurn):

    playerOrBot = startingTurn
    XO = 0
    turn = 1
    gamePlaying = True

    if playerOrBot == 0:
        print("Player start.")
    else:
        print("Computer start.")

    print (InfoBoard[0])
    print (InfoBoard[1])
    print (InfoBoard[2])
    print ("")
    print (gameBoard[0])
    print (gameBoard[1])
    print (gameBoard[2])
    print ("")

    while gamePlaying == True:

        if XO % 2 == 1:
            symbol = "X"
        else:
            symbol = "O"
#computer will count how many empty spaces there are on the board, pick a number in that range, and place its input in that gap.
        if playerOrBot % 2 == 1:
            print("Computer turn.")

            emptySpaces = []

            for space in range(9):
                        row = int((space + 2) / 3 - 1)
                        column = (space - 1) % 3

                        if gameBoard[row][column] == "[ ]":
                            emptySpaces.append(space)

            selectedSpace = emptySpaces[random.randrange(0, len(emptySpaces))]
            gameBoard[int((selectedSpace + 2) / 3 - 1)][(selectedSpace - 1) % 3] = gameBoard[row][column].replace(" ", symbol)

        else:
            print("Player turn.")
            tilePlacer(symbol)

        print (gameBoard[0])
        print (gameBoard[1])
        print (gameBoard[2])
        
        winLose = winCheck()

        if winLose == 1:
            print("Crosses win!")
            gamePlaying = False

        elif winLose == -1:
            print("Noughts win!")
            gamePlaying = False

        elif turn == 9:
            print ("Draw!")
            gamePlaying = False

        XO += 1
        turn += 1
        playerOrBot += 1
    
while gameType > 0:
    gameType = int(input("""What would you like to play?
    0 - Exit
    1 - 2 Players
    2 - Easy
    3 - Medium (not implemented)
    4 - Hard (not implemented)
    """))

    gameBoard = [["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"]]
    InfoBoard = [["[1]", "[2]", "[3]"], ["[4]", "[5]", "[6]"], ["[7]", "[8]", "[9]"]]

    if gameType == 1:
        TwoPlayerGame()
    elif gameType == 2:
        OnePlayerGame(2)
    elif gameType == 3:
        pass
    elif gameType == 4:
        pass
