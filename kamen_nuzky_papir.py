import random
print("vitej v kamen nuzky papir")
print("1. kamen")
print("2. nuzky")
print("3. papir")
print("4. konec")
while True:
    vyber = input("Zadejte číslo akce: ")
    if vyber == "1":
        print("Vybrali jste kamen")
    elif vyber == "2":
        print("Vybrali jste nuzky")
    elif vyber == "3":
        print("Vybrali jste papir")
    elif vyber == "4":
        print("Děkujeme za použití aplikace.")
        break
    else:
        print("Neplatná akce. Zadejte číslo od 1 do 4.")
        continue
    
    pocitac = random.randint(1, 3)
    if pocitac == 1:
        print("Pocitac vybral kamen")
    elif pocitac == 2:
        print("Pocitac vybral nuzky")
    elif pocitac == 3:
        print("Pocitac vybral papir")
        if vyber == "1":
            print("Vyhrál jste!")
        elif vyber == "2":
            print("Prohrál jste!")
        elif vyber == "3":
            print("Je to remíza!")
        else:
            print("Neplatná akce. Zadejte číslo od 1 do 3.")
            continue


        



