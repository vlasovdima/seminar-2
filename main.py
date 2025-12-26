import calculations
import visualization

def main():

    print("=" * 60)
    print("ПРОГРАММА ДЛЯ ПОСТРОЕНИЯ ГРАФИКОВ ФУНКЦИЙ")
    print("=" * 60)

    # Показываем доступные функции
    functions = calculations.get_available_functions()

    print("\nДОСТУПНЫЕ ФУНКЦИИ:")
    print("-" * 40)
    for key, (name, func, desc) in functions.items():
        print(f"{key}. {name:12} - {desc}")

    # Выбираем функцию
    while True:
        choice = input("\nВыберите номер функции (1-7): ")
        if choice in functions:
            func_name, selected_func, desc = functions[choice]
            print(f"\nВыбрана функция: {desc}")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

    # Вводим параметры
    print("\n" + "-" * 40)
    print("ВВЕДИТЕ ПАРАМЕТРЫ:")

    while True:
        try:
            a = float(input("Начало интервала (a): "))
            b = float(input("Конец интервала (b): "))

            if a >= b:
                print("a должно быть меньше b!")
                continue

            step = float(input("Шаг (step): "))

            if step <= 0:
                print("Шаг должен быть положительным!")
                continue

            break
        except ValueError:
            print("Ошибка! Вводите числа.")

    # Вводим точность вывода
    try:
        decimals = int(input("Точность вывода (знаков после запятой, 1-6): "))
        decimals = max(1, min(6, decimals))  # Ограничиваем от 1 до 6
    except:
        decimals = 3
        print(f"Используем точность по умолчанию: {decimals}")

    # Создаем векторы X и Y
    print("\n" + "=" * 60)
    print(f"РАСЧЕТ ФУНКЦИИ {func_name} НА ИНТЕРВАЛЕ [{a}, {b}]")
    print("=" * 60)

    x_values = []
    y_values = []

    # Генерируем значения
    x = a
    point_count = 0

    while x <= b:
        try:
            y = selected_func(x)
            x_values.append(x)
            y_values.append(y)
            point_count += 1
        except Exception as e:
            print(f"Ошибка при x = {x:.2f}: {e}")

        x += step

    # Проверяем, есть ли точки
    if point_count == 0:
        print("Не удалось вычислить ни одной точки!")
        return

    # Выводим информацию о расчете
    print(f"\nРассчитано точек: {point_count}")
    print(f"Шаг: {step}")
    print(f"Диапазон X: от {min(x_values):.{decimals}f} до {max(x_values):.{decimals}f}")
    print(f"Диапазон Y: от {min(y_values):.{decimals}f} до {max(y_values):.{decimals}f}")

    # Используем функции визуализации
    print("\n" + "=" * 60)

    # 1. Выводим таблицу
    visualization.print_table(x_values, y_values, decimals)

    # 2. Строим график
    print("\n" + "=" * 60)
    print("ПОСТРОЕНИЕ ГРАФИКА")
    print("=" * 60)

    title = f"График функции {desc}"
    visualization.plot_graph(x_values, y_values, title)

    # Завершение программы
    print("\n" + "=" * 60)
    print("ПРОГРАММА ЗАВЕРШЕНА")
    print("=" * 60)


# Запускаем программу
if __name__ == "__main__":
    main()