#This is a rock paper scissors game
import random
options=["r","p","s"]
print("<<<<<----- RULES! ----->>>>>")
print("1. Rock beats scissors")
print("2. Scissors beats paper")
print("3. Paper beats rock")
print("All the best!")
def game():
    user_option = input("Choose an option, r for rock, p for paper, s for scissors: ")
    computer_option = random.choice(options)
    if user_option == computer_option:
        print("Its a tie!")
    else:
        if user_option == 'r' and computer_option == 'p':
            print("Computer chose scissors, you won wow.")
        elif user_option == 's' and computer_option == 'p':
            print("Computer chose paper, you won.")
        elif user_option == 'p' and computer_option == 'r':
            print("Computer chose rock, you won.")
        else:
            print("LOOSER HAHA, you lost duh.")

while True:
    game()
    x = input("Firse kheloge kya bhay, Say y or n: ")
    if x == 'n':
        break