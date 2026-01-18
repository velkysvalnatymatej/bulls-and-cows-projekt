"""
autor: Matej 
"""

import random  


# funkce pro vytvoreni cisla
def generate_secret():
    digits = list("123456789")  
    first = random.choice(digits)  
    digits.remove(first)  

    rest = random.sample(digits + ["0"], 3)  
    return first + "".join(rest)  


# funkce pro kontrolu input
def is_valid(guess):
    if not guess.isdigit():  
        return False, "Zadal jsi nečíselné znaky!"
    if len(guess) != 4: 
        return False, "Číslo musí mít přesně 4 číslice!"
    if guess[0] == "0":  
        return False, "Číslo nesmí začínat nulou!"
    if len(set(guess)) != 4:  
        return False, "Číslice se nesmí opakovat!"
    return True, ""  


# vyhodnoceni bulls/cows
def evaluate(secret, guess):
    bulls = sum(1 for i in range(4) if secret[i] == guess[i])  

    cows = sum(1 for ch in guess if ch in secret) - bulls  

    return bulls, cows


# jednotne/mnozne cislo
def bull_text(n):
    return "bull" if n == 1 else "bulls"


def cow_text(n):
    return "cow" if n == 1 else "cows"


def main():
    secret = generate_secret()  
    attempts = 0  

    print("Hi there!")
    print("-----------------------------------------------")
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-----------------------------------------------")

    while True:
        guess = input("Enter a number:\n-----------------------------------------------\n>>> ")

        # overi vstup
        valid, message = is_valid(guess)

        if not valid:
            print(message)  
            print("-----------------------------------------------")
            continue 

        attempts += 1  
        bulls, cows = evaluate(secret, guess)  

        if bulls == 4:
            print("Correct, you've guessed the right number")
            print(f"in {attempts} guesses!")
            print("-----------------------------------------------")

            # hodnoceni vykonu
            if attempts <= 7:
                print("That's amazing!")
            elif attempts <= 12:
                print("That's average.")
            else:
                print("That's not so good.")
            break  
        else:
            print(f"{bulls} {bull_text(bulls)}, {cows} {cow_text(cows)}")
            print("-----------------------------------------------")


if __name__ == "__main__":
    main()
