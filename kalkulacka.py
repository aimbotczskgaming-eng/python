print("cus bus kalkulackus")

def vypocet(a, b, operace):
    if operace == '+':
        return a + b
    elif operace == '-':
        return a - b
    elif operace == '*':
        return a * b
    elif operace == '/':
        if b != 0:
            return a / b
        else:
            return "Chyba: dělení nulou!"
    else:
        return "Neznámá operace."

while True:
    a = float(input("Zadejte první číslo: "))
    b = float(input("Zadejte druhé číslo: "))
    operace = input("Zadejte operaci (+, -, *, /): ")
    vysledek = vypocet(a, b, operace)
    print(vysledek)
    opetovat = input("Chcete provést další výpočet? (ano/ne): ")
    if opetovat.lower() != "ano":
        break
    





