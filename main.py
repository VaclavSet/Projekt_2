"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Václav Setínek
email: vaclav.setinek@seznam.cz
"""

import random
 
# Vytvoření čtyř náhodných číslic (unikátních)
nahodne_cislo = random.sample(range(1, 9), 4)
print("The number you are looking for is:", nahodne_cislo)

def ziskej_cislo():
    cislo = input("Enter a number: ")
    return cislo

def validuj_cislo(cislo):
    # 1) kontrola délky a že jde o číslo
    if len(cislo) != 4 or not cislo.isdigit():
        return False, "You must enter a four-digit number!"
    
    # 2) nesmí začínat nulou
    if cislo[0] == "0":
        return False, "The number must not start with zero."

    # 3) kontrola duplicit (unikátnost číslic)
    if len(set(cislo)) != 4:
        return False, "The numbers must not be repeated!"

    # všechno v pořádku
    return True, "OK"

def vyhodnot_tip(nahodne_cislo, cislo):
    cislo_int = [int(x) for x in cislo]

    bulls = sum(1 for i in range(len(nahodne_cislo)) if nahodne_cislo[i] == cislo_int[i])
    cows = len(set(nahodne_cislo) & set(cislo_int)) - bulls
    return bulls, cows

# Hlavní smyčka hry
pocet_pokusu = 0

print("-" * 40)
print("""I've generated a random 4 digit number for you. 
Let's play a bulls and cows game. (1-9).""")
print("-" * 40)

while True:
    cislo = ziskej_cislo()
    validni, zprava = validuj_cislo(cislo)
    if not validni:
        print(zprava)
        continue
    print(">>>", cislo)

    pocet_pokusu += 1
    bulls, cows = vyhodnot_tip(nahodne_cislo, cislo)
    print(f"{bulls} Bulls, {cows} Cows")
    print("-" * 40)

    if bulls == 4:
        print(f"""Correct, you've guessed the right number {''.join(map(str, nahodne_cislo))} 
        in {pocet_pokusu} guesses""")
        break
print("-" * 40)
print("That's amazing")
print("-" * 40)