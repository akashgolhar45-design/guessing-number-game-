import random

secret_number = random.randint(1, 100)

print("====================================")
print("🎮 Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100")
print("====================================")

attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("📉 Too low! Try again.\n")

        elif guess > secret_number:
            print("📈 Too high! Try again.\n")

        else:
            print(f"\n🎉 Congratulations!")
            print(f"You guessed the correct number: {secret_number}")
            print(f"You took {attempts} attempts.")
            break

    except ValueError:
        print("❌ Please enter a valid number.")