
import pygame
import random
import sys

pygame.init()

# Create the game window
screen = pygame.display.set_mode((900, 650))
pygame.display.set_caption("Rock Paper Scissors")

# Fonts
titleFont = pygame.font.SysFont("arial", 46, bold=True)
largeFont = pygame.font.SysFont("arial", 34, bold=True)
mediumFont = pygame.font.SysFont("arial", 26)
smallFont = pygame.font.SysFont("arial", 20)

# Colors
WHITE = (255, 255, 255)
BLACK = (25, 25, 35)
BLUE = (70, 130, 220)
GREEN = (50, 180, 100)
RED = (210, 70, 70)
GRAY = (110, 110, 120)
LIGHT_GRAY = (190, 190, 200)

# Game variables
userOptions = ["rock", "paper", "scissors"]

userCount = 0
computerCount = 0

userWinCount = 0
computerWinCount = 0
tieCount = 0

userChoice = ""
computerChoice = ""

message = "Choose your move!"

game_state = "menu"
running = True

clock = pygame.time.Clock()

# Buttons
playButton = pygame.Rect(350, 280, 200, 60)
tutorialButton = pygame.Rect(350, 360, 200, 60)
quitButton = pygame.Rect(350, 440, 200, 60)

startButton = pygame.Rect(250, 530, 180, 60)
backButton = pygame.Rect(470, 530, 180, 60)

choiceButtons = {
    "Rock": pygame.Rect(70, 520, 160, 65),
    "Paper": pygame.Rect(270, 520, 160, 65),
    "Scissors": pygame.Rect(470, 520, 160, 65),
    "Random": pygame.Rect(670, 520, 160, 65)
}

playAgainButton = pygame.Rect(250, 490, 180, 60)
menuButton = pygame.Rect(470, 490, 180, 60)


# Display text on the screen
def drawText(text, font, color, x, y):
    textSurface = font.render(text, True, color)
    textRectangle = textSurface.get_rect(center=(x, y))
    screen.blit(textSurface, textRectangle)


# Create a clickable button
def drawButton(rectangle, text, color):
    mousePosition = pygame.mouse.get_pos()

    if rectangle.collidepoint(mousePosition):
        pygame.draw.rect(screen, LIGHT_GRAY, rectangle, border_radius=12)
    else:
        pygame.draw.rect(screen, color, rectangle, border_radius=12)

    drawText(text, mediumFont, WHITE, rectangle.centerx, rectangle.centery)


# Reset the game
def resetGame():
    global userCount, computerCount
    global userWinCount, computerWinCount, tieCount
    global userChoice, computerChoice, message, game_state

    userCount = 0
    computerCount = 0

    userWinCount = 0
    computerWinCount = 0
    tieCount = 0

    userChoice = ""
    computerChoice = ""

    message = "Choose your move!"
    game_state = "playing"


# Computer chooses randomly
def getComputerChoice():
    return random.choice(userOptions)


# Determine the winner
def determineGameResults(userChoice, computerChoice):
    global userCount, computerCount
    global userWinCount, computerWinCount, tieCount
    global message, game_state

    if userChoice == computerChoice:
        tieCount += 1
        message = "Both picked the same object! It's a tie!"

    elif (
        (userChoice == "rock" and computerChoice == "scissors")
        or (userChoice == "paper" and computerChoice == "rock")
        or (userChoice == "scissors" and computerChoice == "paper")
    ):
        userCount += 1
        userWinCount += 1
        message = "You won this round!"

    else:
        computerCount += 1
        computerWinCount += 1
        message = "You lost this round!"

    # Check if either side reached 3 points
    if userCount == 3:
        message = "You won the game! GG!"
        game_state = "game_over"

    elif computerCount == 3:
        message = "The computer won! GG!"
        game_state = "game_over"


# Main menu screen
def welcomeUser():
    drawText("ROCK PAPER SCISSORS", titleFont, WHITE, 450, 160)
    drawText("Welcome to the game!", mediumFont, WHITE, 450, 220)

    drawButton(playButton, "PLAY", GREEN)
    drawButton(tutorialButton, "TUTORIAL", BLUE)
    drawButton(quitButton, "QUIT", RED)


# Tutorial screen
def tutorial():
    drawText("HOW TO PLAY", titleFont, WHITE, 450, 100)

    drawText(
        "The first player to reach 3 points wins!",
        mediumFont, WHITE, 450, 190
    )

    drawText("Rock beats Scissors", mediumFont, WHITE, 450, 260)
    drawText("Scissors beats Paper", mediumFont, WHITE, 450, 310)
    drawText("Paper beats Rock", mediumFont, WHITE, 450, 360)

    drawText(
        "Choose your object by clicking one of the buttons.",
        smallFont, WHITE, 450, 420
    )

    drawButton(startButton, "START", GREEN)
    drawButton(backButton, "BACK", GRAY)


# Actual game screen
def drawGame():
    drawText("ROCK PAPER SCISSORS", titleFont, WHITE, 450, 65)

    drawText("YOUR SCORE", mediumFont, BLUE, 230, 140)
    drawText("COMPUTER SCORE", mediumFont, RED, 670, 140)

    drawText(str(userCount), titleFont, WHITE, 230, 190)
    drawText(str(computerCount), titleFont, WHITE, 670, 190)

    drawText(
        "Your choice: " + (userChoice.title() if userChoice else "---"),
        mediumFont, WHITE, 450, 280
    )

    drawText(
        "Computer choice: " + (computerChoice.title() if computerChoice else "---"),
        mediumFont, WHITE, 450, 330
    )

    drawText(message, mediumFont, GREEN, 450, 410)

    drawText(
        "Wins: " + str(userWinCount)
        + " | Computer wins: " + str(computerWinCount)
        + " | Ties: " + str(tieCount),
        smallFont, LIGHT_GRAY, 450, 465
    )

    for buttonName, buttonRectangle in choiceButtons.items():
        drawButton(buttonRectangle, buttonName, BLUE)


# Game over screen
def drawGameOver():
    drawText("GAME OVER", titleFont, WHITE, 450, 100)
    drawText(message, largeFont, GREEN, 450, 190)

    drawText(
        "Final score: " + str(userCount) + " - " + str(computerCount),
        mediumFont, WHITE, 450, 270
    )

    drawText(
        "Your wins: " + str(userWinCount)
        + " | Computer wins: " + str(computerWinCount)
        + " | Ties: " + str(tieCount),
        smallFont, LIGHT_GRAY, 450, 340
    )

    drawButton(playAgainButton, "PLAY AGAIN", GREEN)
    drawButton(menuButton, "MAIN MENU", BLUE)


# Main Pygame loop
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                mousePosition = event.pos

                # Main menu interactions
                if game_state == "menu":

                    if playButton.collidepoint(mousePosition):
                        resetGame()

                    elif tutorialButton.collidepoint(mousePosition):
                        game_state = "tutorial"

                    elif quitButton.collidepoint(mousePosition):
                        running = False

                # Tutorial interactions
                elif game_state == "tutorial":

                    if startButton.collidepoint(mousePosition):
                        resetGame()

                    elif backButton.collidepoint(mousePosition):
                        game_state = "menu"

                # Game interactions
                elif game_state == "playing":

                    for buttonName, buttonRectangle in choiceButtons.items():

                        if buttonRectangle.collidepoint(mousePosition):

                            if buttonName == "Random":
                                userChoice = random.choice(userOptions)
                            else:
                                userChoice = buttonName.lower()

                            computerChoice = getComputerChoice()

                            determineGameResults(
                                userChoice,
                                computerChoice
                            )

                            break

                # Game over interactions
                elif game_state == "game_over":

                    if playAgainButton.collidepoint(mousePosition):
                        resetGame()

                    elif menuButton.collidepoint(mousePosition):
                        game_state = "menu"

    # Draw the current screen
    screen.fill(BLACK)

    if game_state == "menu":
        welcomeUser()

    elif game_state == "tutorial":
        tutorial()

    elif game_state == "playing":
        drawGame()

    elif game_state == "game_over":
        drawGameOver()

    pygame.display.flip()

    clock.tick(60)


pygame.quit()
sys.exit()
