import math

import matplotlib.pyplot as plt


def bisection(f, a, b, eps, show_steps=False):
    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        raise ValueError("На концах отрезка нет смены знака")
    if fa == 0:
        return a, 0
    if fb == 0:
        return b, 0

    if show_steps:
        print(f"{'Шаг':>3} {'a':>14} {'b':>14} {'c':>14} {'f(c)':>13} {'b - a':>13}")

    steps = 0
    while b - a > eps:
        c = (a + b) / 2
        fc = f(c)
        steps += 1

        if show_steps:
            print(f"{steps:3} {a:14.10f} {b:14.10f} {c:14.10f} {fc:13.5e} {b - a:13.5e}")
        if fc == 0:
            return c, steps

        # Оставляем половину, на концах которой знаки разные.
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc

    # После сужения берём середину последнего отрезка.
    return (a + b) / 2, steps


def f(x):
    return x ** 3 - 6 * x ** 2 + 11 * x - 6


eps = 1e-9

# По пересечениям графика с осью X выбираем три отрезка.
intervals = [(0, 1.4), (1.7, 2.2), (2.7, 3.5)]

xs = []
ys = []
for i in range(401):
    x = i / 100
    xs.append(x)
    ys.append(f(x))

plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black", linewidth=1)
for a, b in intervals:
    plt.axvspan(a, b, color="green", alpha=0.15)
plt.xlim(0, 4)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Локализация трёх корней")
plt.grid()
plt.legend()
plt.tight_layout()

# f(x) = (x - 1)(x - 2)(x - 3), поэтому точные корни равны 1, 2 и 3.
exact_roots = [1, 2, 3]
results = []

for i in range(len(intervals)):
    a, b = intervals[i]
    print(f"\nКорень на [{a}, {b}]. f(a) = {f(a):.4f}, f(b) = {f(b):.4f}")
    root, steps = bisection(f, a, b, eps, show_steps=True)
    exact = exact_roots[i]
    abs_error = abs(root - exact)
    rel_error = abs_error / abs(exact)
    expected_steps = math.ceil(math.log2((b - a) / eps))
    results.append((exact, root, steps, abs_error, rel_error, expected_steps))

print("\nf(x) = (x - 1)(x - 2)(x - 3)")
print(f"{'Точный':>6} {'Численный':>16} {'Шаги':>5} {'Δ':>12} {'δ (доля)':>12} {'По формуле':>11}")
for exact, root, steps, abs_error, rel_error, expected_steps in results:
    print(f"{exact:6} {root:16.12f} {steps:5} {abs_error:12.4e} {rel_error:12.4e} {expected_steps:11}")

print("\nДля корней 1 и 2 число шагов совпало с округлённой вверх оценкой log2((b - a) / eps).")
print("Для корня 3 хватило трёх шагов: середина отрезка оказалась точным корнем.")
print("При одинаковой точности более длинный отрезок обычно требует больше делений.")

plt.show()
