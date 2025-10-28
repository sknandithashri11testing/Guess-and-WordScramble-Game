#Guess number game code:
import random


print("Welcome to the Guess the Number Game!")
print("I have selected a number between 1 and 100.")



secret_number = random.randint(1, 100)

player_guess = None

attempts = 0


while player_guess != secret_number:
    guess_input = input("Enter your guess: ")
    
    
    if not guess_input.isdigit():
        print("Invalid input! Please enter the number.")
        continue

    player_guess = int(guess_input)
    attempts += 1

   
    if player_guess < secret_number:
        print("Too low! Try again after sometime.\n")
    elif player_guess > secret_number:
        print("Too high! Try again after sometime.\n")
    else:
        print(f"🎉 Correct The number was {secret_number}.")
        print(f"You guessed it in {attempts} attempts.")

#Word Cramble:

import random


words = ['python', 'javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium']

print("\nWelcome to the Word Scramble Game!")



original_word = random.choice(words)


scrambled_word = ''.join(random.sample(original_word, len(original_word)))

print(f"Scrambled word: {scrambled_word}")


attempts = 3

while attempts > 0:
    guess = input("Your guess: ").strip().lower()

    
    if guess == original_word:
        print("Correct You unscrambled the word!")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print("Wrong! Try again. ({attempts} attempts left)\n")
        else:
            print(f"Out of attempts! The correct word was '{original_word}'.")