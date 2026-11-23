import math

import matplotlib.pyplot as plt


def f(x):
    return x ** 3 - 2 * x + 2


def df(x):
    return 3 * x ** 2 - 2


def newton(x, eps):
    print(f"\nМетод Ньютона, x0 = {x:g}")
    slope_label = "f'(x)"
    print(f"{'Шаг':>3} {'x':>16} {'f(x)':>14} {slope_label:>12}")
    print(f"{0:3} {x:16.12f} {f(x):14.5e} {df(x):12.5e}")

    for step in range(1, 21):
        slope = df(x)
        if abs(slope) < 1e-15:
            print("Производная слишком близка к нулю.")
            return None, step - 1

        next_x = x - f(x) / slope
        print(f"{step:3} {next_x:16.12f} {f(next_x):14.5e} {df(next_x):12.5e}")
        if abs(f(next_x)) <= eps:
            return next_x, step
        x = next_x

    print("Достигнут предел в 20 итераций.")
    return None, 20


def secant(x0, x1, eps):
    print(f"\nМетод секущих, x0 = {x0:g}, x1 = {x1:g}")
    print(f"{'Шаг':>3} {'x0':>16} {'x1':>16} {'Новый x':>16} {'f(новый x)':>14}")

    for step in range(1, 21):
        f0 = f(x0)
        f1 = f(x1)
        if abs(f1 - f0) < 1e-15:
            print("Знаменатель слишком близок к нулю.")
            return None, step - 1

        x = x1 - f1 * (x1 - x0) / (f1 - f0)
        print(f"{step:3} {x0:16.12f} {x1:16.12f} {x:16.12f} {f(x):14.5e}")
        if abs(f(x)) <= eps:
            return x, step
        x0 = x1
        x1 = x

    print("Достигнут предел в 20 итераций.")
    return None, 20


def bisection(a, b, eps):
    print(f"\nБисекция на [{a}, {b}], f(a) = {f(a):g}, f(b) = {f(b):g}")
    print(f"{'Шаг':>3} {'a':>16} {'b':>16} {'c':>16} {'f(c)':>14} {'b - a':>14}")

    step = 0
    while b - a > eps:
        c = (a + b) / 2
        fc = f(c)
        step += 1
        print(f"{step:3} {a:16.12f} {b:16.12f} {c:16.12f} {fc:14.5e} {b - a:14.5e}")
        if fc == 0:
            return c, step
        if f(a) * fc < 0:
            b = c
        else:
            a = c

    return (a + b) / 2, step


eps = 1e-12
print(f"f(x) = x³ - 2x + 2, eps = {eps:g}")
print("Ньютон и секущие останавливаются при |f(x)| <= eps, бисекция - при b - a <= eps.")

x_extremum = math.sqrt(2 / 3)
print(f"У полинома максимум {f(-x_extremum):.4f} и минимум {f(x_extremum):.4f}.")
print("Обе точки выше оси x, поэтому единственное пересечение находится левее максимума.")

bad_root, bad_steps = newton(0, eps)
newton_root, newton_steps = newton(-2, eps)
secant_root, secant_steps = secant(-2, -1, eps)
bisection_root, bisection_steps = bisection(-2, -1, eps)

print(f"\n{'Метод':<12} {'Старт':<10} {'Корень':>16} {'Шаги':>5}")
print(f"{'Ньютон':<12} {'0':<10} {'Нет сходимости':>16} {bad_steps:5}")
print(f"{'Ньютон':<12} {'-2':<10} {newton_root:16.12f} {newton_steps:5}")
print(f"{'Секущие':<12} {'-2, -1':<10} {secant_root:16.12f} {secant_steps:5}")
print(f"{'Бисекция':<12} {'[-2, -1]':<10} {bisection_root:16.12f} {bisection_steps:5}")

print("\nИз 0 Ньютон переходит в 1, так как f(0) = 2 и f'(0) = -2.")
print("Из 1 он возвращается в 0, так как f(1) = 1 и f'(1) = 1.")
print("Получается цикл 0 -> 1 -> 0, хотя производная в обеих точках ненулевая.")
print("При старте из -2 Ньютон сходится и требует меньше шагов, чем секущие и бисекция.")
print("Бисекция сходится, потому что полином непрерывен и на концах отрезка знаки разные.")

xs = []
ys = []
for i in range(-300, 301):
    x = i / 100
    xs.append(x)
    ys.append(f(x))

plt.plot(xs, ys, label="f(x) = x³ - 2x + 2")
plt.axhline(0, color="black", linewidth=1)
plt.axvspan(-2, -1, color="green", alpha=0.15)
plt.scatter(bisection_root, 0, color="red", label="Корень")
plt.xlim(-3, 3)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("График полинома на [-3, 3]")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()
