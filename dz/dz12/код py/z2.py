import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Табличные значения из условия
x_table = np.linspace(-2.0, 2.0, 9)
y_table = np.abs(x_table)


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


x_test = np.array([-1.75, -0.75, -0.25, 0.25, 0.75, 1.75])
print(f"{'x':>6} | {'|x|':>10} | {'Линейная':>10} | "
      f"{'Ошибка лин.':>12} | {'Лагранж':>10} | {'Ошибка Лагр.':>12}")
print("-" * 75)
for x in x_test:
    true_val = np.abs(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>6.2f} | {true_val:>10.6f} | {lin:>10.6f} | "
          f"{err_lin:>12.6f} | {lag:>10.6f} | {err_lag:>12.6f}")

x_dense = np.linspace(x_table[0], x_table[-1], 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(10, 6))
plt.plot(x_dense, y_linear, 'b-', lw=2, label='линейная интерполяция')
plt.plot(x_dense, y_lagrange, 'r-', lw=1.5, label='полином Лагранжа')
plt.plot(x_dense, np.abs(x_dense), 'k--', lw=1, label='|x| — эталон')
plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы таблицы')
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Интерполяция табличных значений модуля')
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()
script_dir = Path(__file__).resolve().parent
screens_dir = (script_dir.parent if script_dir.name == 'код py' else script_dir) / 'screens'
screens_dir.mkdir(exist_ok=True)
plt.savefig(screens_dir / 'z2-grafik.png', dpi=160)
plt.close()

# Вывод
# Ноль входит в сетку, поэтому |x| линейна на каждом промежутке между соседними
# узлами, а линейная интерполяция точна во всех шести точках.
# Гладкий полином Лагранжа проходит через узлы, но сглаживает излом и отклоняется
# от |x| между узлами. Наибольшая ошибка среди проверенных точек равна 0.532349
# при x = ±1.75. В нуле функция |x| недифференцируема, поэтому стандартная оценка
# погрешности для полинома восьмой степени через девятую производную неприменима.


