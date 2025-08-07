import random

while True:
    choice = str(input("Please enter one of the below\n rock/paper/scissors: ")).lower()
    possible_actions = ["rock","paper","scissors"]
    computers_choice = random.choice(possible_actions)
    print(f"Your choice was {choice} and the computer's choice was {computers_choice}.")

    if choice == computers_choice:
        print("It's a tie!")
    elif choice == "rock":
        if computers_choice == "scissors":
            print("Rock smashes scissors you win!")
        else:
            print("Paper covers rock You loose!")
    elif choice == "paper":
        if computers_choice == "rock":
            print("paper covers rock you win!")
        else:
            print("scissors cut paper You loose!")
    elif choice == "scissors":
        if computers_choice == "paper":
            print("scissors cuts paper you win!")
        else:
            print("rock smashes scissors You loose!")
    play_again = input("Would you like to play again? y/n: ")
    if play_again == "n":
        break
