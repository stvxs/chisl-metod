from pathlib import Path

import matplotlib.pyplot as plt


def newton(f, df, x0, eps=1e-12, max_iter=100):
    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = x - fx / dfx
        journal.append({
            "iter": k,
            "x": x,
            "f(x)": fx,
            "f'(x)": dfx,
            "x_new": x_new,
            "step": abs(x_new - x),
        })
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"


def secant(f, x0, x1, eps=1e-12, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    for k in range(1, max_iter + 1):
        if f_curr - f_prev == 0:
            return x_curr, journal, "zero_denominator"
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({
            "iter": k,
            "x_prev": x_prev,
            "x_curr": x_curr,
            "f_curr": f_curr,
            "x_new": x_new,
            "step": abs(x_new - x_curr),
        })
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev = x_curr, f_curr
        x_curr = x_new
        f_curr = f(x_curr)
    return x_curr, journal, "max_iter"


def bisection(f, a, b, eps=1e-12, max_iter=200):
    journal = []
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        journal.append({"iter": k, "a": a, "b": b, "c": c, "f(c)": fc})
        if fc == 0 or (b - a) < eps:
            return c, journal, "ok"
        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc
    return c, journal, "max_iter"


def f(x):
    return x**3 - 2*x + 2


def df(x):
    return 3*x**2 - 2


eps = 1e-10
runs = (
    ("Ньютон, x0 = 0", newton(f, df, 0, eps)),
    ("Ньютон, x0 = -2", newton(f, df, -2, eps)),
    ("Секущие, x0 = -2, x1 = -1", secant(f, -2, -1, eps)),
    ("Бисекция, [-2, -1]", bisection(f, -2, -1, eps)),
)
for name, (root, journal, status) in runs:
    print()
    print(name)
    for row in journal:
        print(row)
    if status == "ok":
        print(f"Корень {root:.15f}. Итераций {len(journal)}. Статус {status}.")
    else:
        print(f"Корень не найден. Итераций {len(journal)}. Статус {status}.")

# График на [-3, 3].
x_values = [-3 + i / 50 for i in range(301)]
y_values = [f(x) for x in x_values]

plt.figure(figsize=(8, 4))
plt.plot(x_values, y_values)
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.xlim(-3, 3)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("f(x) = x³ − 2x + 2")
plt.grid(alpha=0.3)
plt.tight_layout()
screens = Path(__file__).resolve().parent.parent / "screens"
screens.mkdir(exist_ok=True)
plt.savefig(screens / "z2-grafik.png", dpi=150)
plt.close()


# Вывод
# При x0 = 0 метод Ньютона попадает в цикл 0 -> 1 -> 0
# и останавливается после 100 итераций по лимиту.
# Производная чередуется между -2 и 1, поэтому каждый шаг можно вычислить.
# Модуль шага остаётся равным 1, а значения функции чередуются между 2 и 1.
# При старте с -2 Ньютон находит корень за 5 итераций.
# Метод секущих сходится за 8 итераций, бисекция - за 35.
