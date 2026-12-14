from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

def linear_interp(x_nodes, y_nodes, x):
    """
    Кусочно-линейная интерполяция.
    Ищет отрезок [x_i, x_{i+1}], содержащий x, и вычисляет y на прямой.
    """
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")


def lagrange(x_nodes, y_nodes, x):
    """
    Интерполяционный полином Лагранжа.
    Суммирует y_i * L_i(x), где L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).
    """
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result


hours = np.arange(0, 24, 2)
temperatures = np.array([
    15.2, 14.1, 13.5, 14.8, 17.2, 20.5,
    23.1, 24.0, 23.2, 20.1, 17.5, 15.8,
])
missing_hour = 12
known = hours != missing_hour
reference = temperatures[~known][0]
x_table = hours[known]
y_table = temperatures[known]

lin_12 = linear_interp(x_table, y_table, missing_hour)
lag_12 = lagrange(x_table, y_table, missing_hour)

print("Восстановление температуры в 12:00 (эталон 23.1 °C)")
print(f"{'Метод':<10} | {'Темп., °C':>10} | {'Абс. ошибка, °C':>16} | {'Отн. ошибка, %':>15}")
for method, value in [("Линейная", lin_12), ("Лагранж", lag_12)]:
    absolute_error = abs(value - reference)
    relative_error = 100 * absolute_error / abs(reference)
    displayed_value = Decimal(str(value)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    print(f"{method:<10} | {displayed_value:>10.1f} | {absolute_error:>16.3f} | "
          f"{relative_error:>15.2f}")

print("\nСравнение в дополнительных точках")
print(f"{'Час':>4} | {'Линейная, °C':>13} | {'Лагранж, °C':>13} | {'Разница, °C':>12}")
for x in [3, 7, 13, 19]:
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    print(f"{x:>4} | {lin:>13.3f} | {lag:>13.3f} | {abs(lin - lag):>12.3f}")

x_dense = np.linspace(0, 22, 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(10, 6))
plt.plot(x_dense, y_linear, 'b-', label='линейная интерполяция')
plt.plot(x_dense, y_lagrange, 'r-', label='полином Лагранжа')
plt.plot(x_table, y_table, 'ko', label='узлы таблицы')
plt.plot(missing_hour, lin_12, 'bs', markersize=7, label='линейная оценка в 12:00')
plt.plot(missing_hour, lag_12, 'ro', markersize=11, markerfacecolor='none',
         label='оценка Лагранжа в 12:00')
plt.plot(missing_hour, reference, 'kx', markersize=7, label='измерение в 12:00')
plt.xticks(hours)
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Восстановление температуры в 12:00')
plt.xlabel('Час')
plt.ylabel('Температура, °C')
plt.tight_layout()

script_dir = Path(__file__).resolve().parent
screens_dir = (script_dir.parent if script_dir.name == 'код py' else script_dir) / 'screens'
screens_dir.mkdir(exist_ok=True)
plt.savefig(screens_dir / 'z3-grafik.png', dpi=160)
plt.close()

# Вывод
# В 12:00 полином Лагранжа оказался точнее: абсолютная ошибка составила
# 0.037 °C против 0.850 °C у линейной интерполяции.
# Около полудня температура меняется плавно, и многочлен по 11 узлам
# учитывает кривизну температурной кривой.
# В дополнительных точках методы расходятся на 0.169–0.609 °C,
# а без эталона определить более точный метод в этих точках нельзя.
# При 20 узлах степень многочлена могла бы достичь 19, что увеличило бы
# риск колебаний между узлами, особенно у краёв равномерной сетки.
