import random
print("<<<--- RULES --->>>")
print("1. You have to guess a number between 1 to 100.")
print("2. If you guessed the correct number, you win!")
print("3. Your number of attempts to guess the SAHI number will be counted.")
def play():
    number = random.randint(1,100)
    attempt=0
    while True:
        guess = int(input("Enter your guess: "))
        attempt += 1
        if guess < number:
            print("Your guess is too low. Try again.")
        elif guess > number:
            print("Your guess is too high. Try again.")
        else:
            print(f"Congratulations! You guessed the correct number {number} in {attempt} attempts.")
            break

play()