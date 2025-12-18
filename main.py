"""
Projekt2: "Bulls and Cows"
"""

import random
import time

SEPARATOR = "-" * 47

def generate_secret() -> str:
    """
    Vygeneruje náhodné 4místné číslo s unikátními číslicemi. Číslo nesmí začínat nulou.
    """
    digits = list("123456789")
    first = random.choice(digits)
    
    digits.append("0")
    digits.remove(first)
    
    rest = random.sample(digits, 3)
    return first + "".join(rest)

def calculate_bulls_cows(secret: str, guess: str) -> tuple[int, int]:
    """
    Spočítá počet býků (bull/s) a krav (cow/s).
    Bulls: Správná číslice na správné pozici.
    Cows: Správná číslice, ale na špatné pozici.
    """
    bulls = sum(1 for s, g in zip(secret, guess) if s == g)
    common_digits = len(set(secret) & set(guess))
    cows = common_digits - bulls
    return bulls, cows

def pluralize(count: int, word: str) -> str:
    """
    Vrátí slovo v jednotném nebo množném čísle v závislosti na počtu.
    Např.: 1 bull, 2 bulls, 1 cow, 2 cows.
    """
    return f"{count} {word}" if count == 1 else f"{count} {word}s"

def get_user_input() -> str:
    """
    Získá od hráče vstupní hodnoty a ověří jejich validitu.
    
    Podmínky:
    - Musí obsahovat 4 znaky.
    - Musí obsahovat pouze číslice.
    - Nesmí začínat nulou.
    - Číslice se v hádaném čísle nesmí opakovat - musí být unikátní.
    """
    while True:
        guess = input("Enter a number:\n" + SEPARATOR + "\n>>> ")
        
        # Kontrola délky a zda jsou to jen číslice
        if len(guess) != 4 or not guess.isdigit():
            print("Error: Enter exactly 4 digits.")
            continue
            
        # Kontrola (ne)splnění podmínky, že nula nesmí být na začátku čísla
        if guess.startswith("0"):
            print("Error: Number cannot start with 0.")
            continue
            
        # Kontrola duplicit ("set" odstraní opakující se číslice, např nesmí být 1021)
        if len(set(guess)) != 4:
            print("Error: Digits must be unique.")
            continue
            
        return guess

def main():
    print("Hi there!")
    print(SEPARATOR)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEPARATOR)

    while True:
        secret = generate_secret()
        guesses = 0
        start_time = time.time()

        # Vnitřní herní smyčka (jedno kolo hry)
        while True:
            guess = get_user_input()
            guesses += 1
            
            bulls, cows = calculate_bulls_cows(secret, guess)
            
            print(f"{pluralize(bulls, 'bull')}, {pluralize(cows, 'cow')}")
            print(SEPARATOR)

            if bulls == 4:
                end_time = time.time()
                duration = round(end_time - start_time, 2)
                print("Correct, you've guessed the right number")
                print(f"in {guesses} guesses!")
                print(f"Time: {duration} seconds")
                print(SEPARATOR)
                print("That's amazing!")
                break
        
        # Dotaz na zahájení nové hry nebo ukončení programu
        play_again = input("Do you want to play again? (y/n): ")
        if play_again.lower() != 'y':
            print("Thanks for playing! Bye.")
            break
        print(SEPARATOR)
        print("Starting a new game...")
        print(SEPARATOR)

if __name__ == "__main__":
    main()