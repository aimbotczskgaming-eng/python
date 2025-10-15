import random
import string  
print("Vitej v generatoru hese čuraku")

def generator_hesla(delka):
    znaky = string.ascii_letters + string.digits + string.punctuation
    heslo = ''.join(random.choice(znaky) for _ in range(delka))
    return heslo

while True:
    delka = int(input("Zadej délku hesla: "))
    if delka <= 0:
        print("Délka hesla musí být kladné číslo kdy bys nevěděl kryple")
    else:
        heslo = generator_hesla(delka)
        print("Vygenerované heslo:", heslo)
        break
        

pokracovat = input("Chces vygenerovat další heslo zmrde? (ano/ne): ")
if pokracovat.lower() != "ano":
    print("uzivej hesla zmrde")



