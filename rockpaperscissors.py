import random
options = ["r", "p", "s"]
def rules():
    print("Rock beats Scissors")
    print("Scissors beats Paper")
    print("Paper beats Rock")
    print("If both players choose the same option, it's a tie.")
    print("All the best for the game!")
def play_game():
    user_choice = input("Enter ur choice (r for rock, p for paper, s for scissors):")
    if user_choice not in options:
        print("Invalid choice. Please choose again.")
        return play_game()
    else:
        comp_choice = random.choice(options)
        print("Computer chose:", comp_choice)
        if user_choice == comp_choice:
            print("It's a tie!")
        elif (user_choice == "r" and comp_choice == "s"):
            print("You win! Rock beats Scissors.")
        elif (user_choice == "s" and comp_choice == "p"):
            print("You win! Scissors beats Paper.")
        elif (user_choice == "p" and comp_choice == "r"):
            print("You win! Paper beats Rock.")
        else:
            print("You lose! Better luck next time.")

while True:
    rules()
    play_game()
    play_again = input("Do you want to play again? (y/n): ")
    if play_again != "y":
        print("Thanks for playing! Goodbye.")
        break