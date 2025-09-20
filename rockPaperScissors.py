import random
name = input('What is your name: ')
playerWins = 0
computerWins = 0

choices = ['rock', 'paper', 'scissors']

while True:
    playerInput = input('Type Rock/Paper/Scissors or Q to quit: ').lower()
    if playerInput == 'q':
        break

    if playerInput not in choices:
        continue

    randomNumber = random.randint(0, 2)
    # rock: 0, paper: 1, scissors:2

    computerPick = choices[randomNumber]
    print(f'Computer has chosen {computerPick}.')

    if playerInput == 'rock' and computerPick == 'scissors':
        print(f'{name} Wins')
        playerWins += 1

    elif playerInput == 'paper' and computerPick == 'rock':
        print(f'{name} Wins')
        playerWins += 1

    elif playerInput == 'scissors' and computerPick == 'paper':
        print(f'{name} Wins')
        playerWins += 1

    elif playerInput == computerPick:
        print('Tie, try again.')

    else:
        print('You lost')
        computerWins += 1

print(f'You have lost {computerWins} games and won {playerWins} games')
print('Goodbye') 