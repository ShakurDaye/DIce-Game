import random

#loop
while True:
    choice = input('Roll the Dice brother? (y/n) ').upper()
    if choice == 'Y':
        die1 = random.randint(1,12)
        die2 = random.randint(1, 12)
        print(f'{die1}, {die2}')
    elif choice == 'n':
        print('Thanks for playing young buck')
        break
    else:
        print("Sorry Cant Help You!")