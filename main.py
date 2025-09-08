age = int(input("Введите ваш возраст: "))
if age < 10:
    print("Ты ещё малышь")
if age < 20:
    print("Ты ещё подросток")
if age < 45:
    print("Ты молодёж")
if age < 100:
    print("Ты уже пенсионер")
else:
    print("Некорректный возраст")