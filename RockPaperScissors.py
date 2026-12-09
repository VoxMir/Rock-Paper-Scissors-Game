import time as tm
import sys
import random 

def welcomeUser():
    print('''████   ███   ███  █   █    ████   ███  ████  █████ ████      ████  ███  ███  ████  ████  ███  ████   ████ 
█   █ █   █ █     █  █     █   █ █   █ █   █ █     █   █    █     █      █  █     █     █   █ █   █ █     
████  █   █ █     ███      ████  █████ ████  ████  ████      ███  █      █   ███   ███  █   █ ████   ███  
█  █  █   █ █     █  █     █     █   █ █     █     █  █         █ █      █      █     █ █   █ █  █      █ 
█   █  ███   ███  █   █    █     █   █ █     █████ █   █    ████   ███  ███ ████  ████   ███  █   █ ████  ''')
    print('Welcome to Rock Paper Scissors!')
    tm.sleep(2)
    while True:
        getUserTutorial = input('Would you like to play against the computer (C)? Or a tutorial first (T)? C/T: ')
        if getUserTutorial.lower() == 'c':
            print('The game begins!')
            tm.sleep(2)
            break
        elif getUserTutorial.lower() == 't':
            tutorial()
        else:    
            print('You have not made a choice yet!')
            continue

def tutorial():
    print('You will be playing against the computer, and whichever side reaches 3 points first wins!')
    tm.sleep(3.5)
    print('There are three objects: Rock, Paper and Scissors')
    tm.sleep(3.5)
    print('Rock is weak against paper, strong against scissors | --> | (Paper > Rock > Scissors)')
    tm.sleep(3.5)
    print('Paper is weak against scissors, strong against rock | --> | (Scissors > Paper > Rock)')
    tm.sleep(3.5)
    print('Scissors is weak against rock, strong against paper | --> | (Rock > Scissors > Paper)')
    tm.sleep(3.5)
    print('Either side picks an object of the three')
    tm.sleep(3)
    print('and the results will return a round loss/win/tie based on the rules above')
    tm.sleep(3)
    userTutorialConfirmation = input('Type \'Y\' to continue, \'R\' to repeat the rules, \'N\' to exit: ')
    if userTutorialConfirmation.lower() == 'y':
        print('The game begins!')
        tm.sleep(2)
        determineGameResults(0,0,0,0,0)
    elif userTutorialConfirmation.lower() == 'r':
        tutorial()
    else:
        print('Thanks for checking out Rock Paper Scissors!')
        sys.exit()



def getUserChoice():
    userOptions = ['rock', 'paper', 'scissors']
    while True:
        userTurn = input('Choose one of the following -> Rock/Paper/Scissors/Random: ')
        if userTurn.lower() == userOptions[0]:
            print('You have picked')
            print(''''████   ███   ███  █   █ 
█   █ █   █ █     █  █  
████  █   █ █     ███   
█  █  █   █ █     █  █  
█   █  ███   ███  █   █ ''')
            return userOptions[0]
        elif userTurn.lower() == userOptions[1]:
            print('You have picked')
            print('''████   ███  ████  █████ ████  
█   █ █   █ █   █ █     █   █ 
████  █████ ████  ████  ████  
█     █   █ █     █     █  █  
█     █   █ █     █████ █   █ ''')
            return userOptions[1]
        elif userTurn.lower() == userOptions[2]:
            print('You have picked')
            print(''' ████  ███  ███  ████  ████  ███  ████   ████ 
█     █      █  █     █     █   █ █   █ █     
 ███  █      █   ███   ███  █   █ ████   ███  
    █ █      █      █     █ █   █ █  █      █ 
████   ███  ███ ████  ████   ███  █   █ ████  ''')
            return userOptions[2]
        elif userTurn.lower() == 'random':
            print('The game is picking a random choice for you!')
            tm.sleep(2)
            print('Just a moment!')
            userPickRandom = random.choice(userOptions)
            tm.sleep(3)
            print('The computer has picked', userPickRandom, 'for you!')
            return userPickRandom
        else:
            print('The choice you have entered does not exist!')
            continue




def getComputerChoice():
    tm.sleep(2)
    print('The computer is choosing a turn: ')
    tm.sleep(2)
    rockGame = ['''████   ███   ███  █   █ 
█   █ █   █ █     █  █  
████  █   █ █     ███   
█  █  █   █ █     █  █  
█   █  ███   ███  █   █ ''', '''████   ███  ████  █████ ████  
█   █ █   █ █   █ █     █   █ 
████  █████ ████  ████  ████  
█     █   █ █     █     █  █  
█     █   █ █     █████ █   █ ''', ''' ████  ███  ███  ████  ████  ███  ████   ████ 
█     █      █  █     █     █   █ █   █ █     
 ███  █      █   ███   ███  █   █ ████   ███  
    █ █      █      █     █ █   █ █  █      █ 
████   ███  ███ ████  ████   ███  █   █ ████  ''']
    computerRandomPick = random.choice(rockGame)
    print('Computer has chosen')
    print(computerRandomPick)
    return computerRandomPick




def determineGameResults(userCount, computerCount, userWinCount, computerWinCount, tieCount):
    userChoice = getUserChoice()
    computerChoice = getComputerChoice()
    if userChoice.lower() == 'rock':
        if computerChoice.lower() == 'paper':
            computerCount = computerCount + 1
            computerWinCount = computerWinCount + 1
            tm.sleep(2)
            print('You lost this round! The computer gets', computerCount, 'points!')
        elif computerChoice.lower() == 'rock':
            tieCount = tieCount + 1
            tm.sleep(2)
            print('Both picked the same one! It\'s a tie!')
            tm.sleep(1)
            print('Current round count: ', userCount, 'for the user and', computerCount, 'for the computer!')
        else:
            userCount = userCount + 1
            userWinCount = userWinCount + 1
            tm.sleep(2)
            print('You won this round! You get', userCount, 'point!')
    elif userChoice.lower() == 'paper':
        if computerChoice.lower() == 'scissors':
            computerCount = computerCount + 1
            computerWinCount = computerWinCount + 1
            tm.sleep(2)
            print('You lost this round! The computer gets', computerCount, 'points!')
        elif computerChoice.lower() == 'paper':
            tieCount = tieCount + 1
            tm.sleep(2)
            print('Both picked the same one! It\'s a tie!')
            tm.sleep(1)
            print('Current round count: ', userCount, 'for the user and', computerCount, 'for the computer!')
        else:
            userCount = userCount + 1
            userWinCount = userWinCount + 1
            tm.sleep(2)
            print('You won this round! You get', userCount, 'point!')
    else:
        if computerChoice.lower() == 'rock':
            computerCount = computerCount + 1
            computerWinCount = computerWinCount + 1
            tm.sleep(2)
            print('You lost this round! The computer gets', computerCount, 'points!')
        elif computerChoice.lower() == 'scissors':
            tieCount = tieCount + 1
            tm.sleep(2)
            print('Both picked the same one! It\'s a tie!')
            tm.sleep(1)
            print('Current round count: ', userCount, 'for the user and', computerCount, 'for the computer!')
        else:
            userCount = userCount + 1
            userWinCount = userWinCount + 1
            tm.sleep(2)
            print('You won this round! You get', userCount, 'point!')
    while True:
        if computerCount == 3:
            tm.sleep(2)
            print('The computer has won against the user! GG')
            tm.sleep(2)
            print('Final statistics:', 'User wins:', userWinCount, 'Computer wins:', computerWinCount, 'Tie count:', tieCount)
            tm.sleep(3)
            playAgain = input('Would you like to play again? Y/N: ')
            if playAgain.lower() == 'y':
                welcomeUser()
            else:
                print('Thank you for playing Rock Paper Scissors!')
                sys.exit()
                break
        elif userCount == 3:
            tm.sleep(2)
            print('The user has won against the computer! GG')
            tm.sleep(2)
            print('Final statistics:', 'User wins:', userWinCount, 'Computer wins:', computerWinCount, 'Tie count:', tieCount)
            tm.sleep(3)
            playAgain = input('Would you like to play again? Y/N: ')
            if playAgain.lower() == 'y':
                welcomeUser()
            else:
                print('Thank you for playing Rock Paper Scissors!')
                sys.exit()
                break
        else:
            tm.sleep(2)
            determineGameResults(userCount, computerCount, userWinCount, computerWinCount, tieCount)


welcomeUser()
determineGameResults(0,0,0,0,0)