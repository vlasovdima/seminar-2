def print_table(x_values, y_values, decimals=3):

    print("\n" + "=" * 50)
    print("ТАБЛИЦА ЗНАЧЕНИЙ")
    print("=" * 50)

    # Форматируем числа с заданной точностью
    format_str = f"{{:.{decimals}f}}"

    print("X:", end=" ")
    for x in x_values:
        print(format_str.format(x).rjust(decimals + 5), end=" ")
    print()

    print("Y:", end=" ")
    for y in y_values:
        print(format_str.format(y).rjust(decimals + 5), end=" ")
    print()

    print("=" * 50)
    print(f"Всего точек: {len(x_values)}")


def plot_graph(x_values, y_values, title="График функции"):
    """
    Строит график функции
    x_values: список значений X
    y_values: список значений Y
    title: заголовок графика
    """
    try:
        # Проверяем, установлена ли matplotlib
        import matplotlib.pyplot as plt

        # Настраиваем график
        plt.figure(figsize=(10, 6))
        plt.plot(x_values, y_values, 'b-', linewidth=2)
        plt.plot(x_values, y_values, 'ro', markersize=4)

        # Добавляем сетку и подписи
        plt.grid(True, alpha=0.3)
        plt.title(title, fontsize=14)
        plt.xlabel("X", fontsize=12)
        plt.ylabel("Y", fontsize=12)

        # Добавляем точки на оси
        plt.axhline(y=0, color='k', linewidth=0.5)
        plt.axvline(x=0, color='k', linewidth=0.5)

        plt.show()

    except ImportError:
        print("\n" + "=" * 50)
        print("Библиотека matplotlib не установлена")
        print("=" * 50)
        print("Для построения графиков установите matplotlib:")
        print("!pip install matplotlib")

        # Альтернативный текстовый график
        print("\nТекстовое представление графика:")
        print("-" * 50)

        # Находим диапазоны
        y_min = min(y_values)
        y_max = max(y_values)

        # Простой текстовый график
        print(f"Диапазон Y: от {y_min:.2f} до {y_max:.2f}")

        # Создаем упрощенный график
        print("\nУпрощенный график:")
        for i, (x, y) in enumerate(zip(x_values, y_values)):
            bar_length = int(30 * (y - y_min) / (y_max - y_min)) if y_max != y_min else 15
            print(f"X={x:6.2f}: " + "█" * bar_length + f" {y:7.3f}")