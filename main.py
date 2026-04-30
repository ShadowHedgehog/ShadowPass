import string
import secrets
import random
import time
import sys
import os
from colorama import Fore, Style, init
# ShadowPass
# By: https://github.com/ShadowHedgehog
init(autoreset=True)

def check_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    
    score = sum([has_upper, has_lower, has_digit, has_symbol])
    
    if length >= 16 and score == 4:
        return "Excellent"
    elif length >= 12 and score >= 3:
        return "Strong"
    elif length >= 8 and score >= 2:
        return "Moderate"
    else:
        return "Weak"

def generate_pass():
    print(Fore.RED + "------ ShadowPass ------")
    # ------ Config ------
    min_value = 8
    # ------ Config End ------

    try:
        max_value = int(input(f"What shold the max character limit be? (min {min_value}): "))
        if max_value < min_value:
            max_value = min_value
        count = int(input("How many passwords would you like to generate? "))
        use_symbols = input("Would you like to include symbols? (y/n): ").lower() == 'y'
    except ValueError:
        print(Fore.YELLOW + "Something went wrong: You did not provide a valid input for a question so using defaults.")
        max_value, count, use_symbols = 12, 1, False

    chars = string.ascii_letters + string.digits
    if use_symbols:
        chars += string.punctuation

    results = []

    for i in range(count):
        current_length = random.randint(min_value, max_value)
        pwd = "".join(secrets.choice(chars) for _ in range(current_length))
        strength = check_strength(pwd)
        results.append((pwd, strength))

    print(Fore.CYAN + "Generated Passwords:")
    print(f"\n{'#':<3} | {'Password':<20} | {'Strength'}")
    print("-" * 45)
    
    with open("passwords.txt", "w") as f:
        f.write("Generated Passwords:\n" + "="*26 + "\n")
        for idx, (p, s) in enumerate(results, 1):
            output = f"{idx:<3} | {p:<20} | {s}"
            print(output)
            f.write(f"{idx}. {p} ({s})\n")

    print(Fore.MAGENTA + "\nNOTE: The strength just gives you an estimation of how difficult it is to crack the password.")
    print("\nThe generated passwords has been saved to a new file called 'passwords.txt'.")
    time.sleep(15)
    sys.exit()





def show_about():
    print(Fore.RED + "\n------ About ShadowPass ------")
    print("Developer: https://github.com/ShadowHedgehog")
    print("ShadowPass is an open sourced cross-platform password generator made in Python.")
    print("This tool is open sourced under the MIT license so you can always take a look at the code to ensure it is safe to run.")
    print(".")
    print("No obfuscated code, no paywalls, no catches, 100% free and open sourced.")
    print(".")
    print("If you got this tool from anywhere but https://github.com/ShadowHedgehog/ShadowPass")
    print("Then please look at the code before running it. Someone could inject malware into the scripts with their forks.")
    print(".")
    print(Fore.MAGENTA + "DISCLAIMER: The creator of this tool is not a security engineer. This tool was made for educational purposes.")
    print(Fore.MAGENTA + "The creator of this tool is not responsible for anything you do with this tool. Use at your own risk!")
    input("\nPress Enter to return to menu...")

def program_loop():
    while True:
        print(Fore.RED + "------ ShadowPass ------")
        print(Fore.GREEN + "1. Generate Passwords")
        print(Fore.YELLOW + "2. About / Info")
        print(Fore.MAGENTA + "3. Exit")
        choice = input(Fore.WHITE + "\nSelect an option (1-3): ")
        match choice:
            case "1":
                generate_pass()
            case "2":
                show_about()
            case "3":
                print(Fore.MAGENTA + "Goodbye!")
                time.sleep(3)
                break
            case _:
                print(Fore.RED + "Invalid choice, try again.")

if __name__ == "__main__":
    program_loop()
