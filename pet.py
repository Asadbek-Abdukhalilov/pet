print("Привет! Создай своего питомца.")

name=input("Как назовёшь своего питомца?")

print(f"Отлично! У тебя есть питомец по имени {name}")

hunger=5 

happy=5

print(f"Голод: {hunger}")
print(f"Счастье: {happy}")

while True:
    print("Что будем делать?")
    print("1. Покормить")
    print("2. Поиграть")
    print("3. Узнать статус")
    print("4. Выйти")
    choice = input("Твой выбор: ")

    if choice == "1":
        print("Ты покормил питомца!❤")

    elif choice == "2":
        print("Ты поиграл с питомцем!😸")

    elif choice == "3":
        print("С твоим питомцем все хорошо!😺")

    elif choice =="4":
        print("Пока😿")
        break
    else:
        print("Такой команды нет, попробуй ещё раз.")
        