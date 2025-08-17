import random

easy_words = ["apple", "train", "tiger", "money", "india"]
medium_words = ["python", "bottle", "monkey", "planet", "laptop"]
hard_words = ["elephant", "diamond", "umbrella", "computer", "mountain"]

print("Welcome to the password guessing game")
print("Choose a difficulty level: easy, medium , hard")

level = input("Enter Difficulty: ").lower()
if level == "easy":
    words = easy_words
elif level == "medium":
    words = medium_words
elif level == "hard":
    words = hard_words
else:
    print("Invalid Choice. Defaulting to easy level") 
    words = easy_words

secret = random.choice(words)
attempts = 0
print("\nGuess the secret password!")

while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1
    
    if guess == secret:
        print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
    
        choice = input("Do you want to continue guessing? (yes/no): ").strip().lower()
        if choice == "no":
            break
        else:         
            secret = random.choice(words)
            attempts = 0
            print("\nOkay! A new secret word has been chosen. Keep guessing...")
            continue  
    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    print("Hint:", hint)

print("Game Over.")
