import random

number = random.randint(1,11)
playing = True
print("I will generate a number from 1 to 10 and you have to guess it.")
while playing:
    guess = int(input("What do you think my number is? Enter it below: \n"))
    if guess == number:
        print("You have guessed my number correctly! You win.")
        break
    else:
        print("Sorry! You guessed it wrong. Please try again.")
