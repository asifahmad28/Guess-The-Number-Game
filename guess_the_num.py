# guess_the_number.py
import random

def play_game():
    print("=== Guess the Number ===")
    low, high = 1, 100
    secret = random.randint(low, high)
    attempts = 0

    print(f"Ami 1 theke 100 moddhe ekta number vebe rekhechi. Tumi guess koro!")
    while True:
        attempts += 1
        guess_input = input(f"Attempt #{attempts} — Tomar guess: ").strip()

        # ইনপুট ভ্যালিডেশন
        if not guess_input.isdigit():
            print("Doya kore ekta puro number likho (e.g. 42).")
            attempts -= 1  # ভুল ইনপুটে কাউন্ট বাড়বে না
            continue

        guess = int(guess_input)
        if guess < low or guess > high:
            print(f"Number ta {low} theke {high} er moddhe hote hobe.")
            attempts -= 1
            continue

        if guess < secret:
            print("Boro number bolo (Too low).")
        elif guess > secret:
            print("Chhoto number bolo (Too high).")
        else:
            print(f"অভিনন্দন! তোমার জেতা হয়েছে — সঠিক সংখ্যা {secret}।")
            print(f"মোট চেষ্টা: {attempts}")
            break

def main():
    while True:
        play_game()
        again = input("Arektu khelba? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("ধন্যবাদ! আবার খেলু।")
            break

if __name__ == "__main__":
    main()
