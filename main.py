def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b

def average(numbers):
    if not numbers:
        raise ValueError("Список пуст")
    return sum(numbers) / len(numbers)
def get_number(prompt):
    """Запрашивает число с проверкой корректности."""
    while True:
        try:
            return float(input(prompt).replace(',', '.'))
        except ValueError:
            print("Ошибка. Введите точное число.")

def get_numbers_list():
    """Запрашивает список чисел через пробел."""
    while True:
        raw = input("Введите числа через пробел: ").strip()
        if not raw:
            print("Ошибка. Список пуст.")
            continue
        try:
            return [float(x.replace(',', '.')) for x in raw.split()]
        except ValueError:
            print("Ошибка. Все элементы должны быть числами.")

def main():
    while True:
        print("\nПростой калькулятор")
        print("1. Сложение")
        print("2. Вычитание")
        print("3. Умножение")
        print("4. Деление")
        print("5. Среднее арифметическое")
        print("0. Выход")

        choice = input("Выберите пункт: ").strip()

        if choice == "0":
            print("Работа завершена.")
            break

        elif choice in ("1", "2", "3", "4"):
            a = get_number("Введите первое число: ")
            b = get_number("Введите второе число: ")

            if choice == "1":
                print(f"Результат: {a + b}")
            elif choice == "2":
                print(f"Результат: {a - b}")
            elif choice == "3":
                print(f"Результат: {a * b}")
            elif choice == "4":
                if b == 0:
                    print("Ошибка. Деление на ноль невозможно.")
                else:
                    print(f"Результат:{a / b}")

        elif choice == "5":
            nums = get_numbers_list()
            print(f"Среднее арифметическое: {sum(nums) / len(nums)}")
        elif choice == '6':
            print("\n*** Помощь ***")
            print("1-5: арифметические операции и среднее значение.")
            print("0: выход из программы.")

        else:
            print("Ошибка: введите число от 0 до 6 согласно списку меню.")

if __name__ == "__main__":
    main()
