todo_list = []

def ukaz_menu():
    print("1. Přidat úkol")
    print("2. Zobrazit úkoly")
    print("3. Vymazat úkol")
    print("4. Konec")

def ukaz_ukol():
    if not todo_list:
        print("Seznam úkolů je prázdný.")
    else:
        for index, task in enumerate(todo_list, start=1):
            print(f"{index}. {task}")
def pridej_ukol():
    task = input("Zadejte nový úkol: ")
    todo_list.append(task)
    print("Úkol byl přidán.")

def vymaz_ukol():
    if not todo_list:
        print("Seznam úkolů je prázdný.")
    else:
        ukaz_ukol()
        index = int(input("Zadejte číslo úkolu, který chcete vymazat: "))
        if 1 <= index <= len(todo_list):
            removed_task = todo_list.pop(index - 1)
            print(f"Úkol '{removed_task}' byl vymazán.")
        else:
            print("Neplatné číslo úkolu.")
while True:
    ukaz_menu()
    choice = input("Zadejte číslo akce: ")
    if choice == "1":
        pridej_ukol()
    elif choice == "2":
        ukaz_ukol()
    elif choice == "3":
        vymaz_ukol()
    elif choice == "4":
        print("Děkujeme za použití aplikace.")
        break
    else:
        print("Neplatná akce. Zadejte číslo od 1 do 4.")

    

