while True:
    print("========== КАЛЬКУЛЯТОР ==========")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("0. Выход")
    user_choice = input("Выберите действие: ")


    if user_choice == "1":
        print("Вы выбрали сложение.")
        first_num = int(input("Введите первое число: "))
        second_num = int(input("Введите второе число: "))
        result = first_num + second_num
        print("Вывод:", result)
    elif user_choice == "2":
        print("Вы выбрали вычитание.")
        first_num = int(input("Введите первое число: "))
        second_num = int(input("Введите второе число: "))
        result = first_num - second_num
        print("Вывод:", result)
    elif user_choice == "3":
        print("Вы выбрали умножение.")
        first_num = int(input("Введите первое число: "))
        second_num = int(input("Введите второе число: "))
        result = first_num * second_num
        print("Вывод:", result)
    elif user_choice == "4":
        print("Вы выбрали деление.")
        first_num = int(input("Введите первое число: "))
        second_num = int(input("Введите второе число: "))
        if second_num == 0:
            print("На ноль делить нельзя!")
        if second_num != 0 and second_num > 0:
            result = first_num / second_num
            print("Вывод:", result)
    elif user_choice == "0":
        print("Выход.")
        break
    else:
        print("Вы ввели неправильную цифру!")


