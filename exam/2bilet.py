import math

def newton(f, df, x0, eps=1e-12, max_iter=100):

    journal = []
    x = x0
    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"
        x_new = round(x - fx / dfx, 4)  # Округляем результат каждого шага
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


def print_journal_newton(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'x':>14} | {'f(x)':>14} | {'f\'(x)':>14} | {'шаг':>10}")
    print("-" * 70)
    for row in journal:
        print(f"{row['iter']:>3} | {row['x']:>14.10f} | {row['f(x)']:>14.3e} | "
              f"{row['f\'(x)']:>14.3e} | {row['step']:>10.2e}")

        
# Данные билета 2
f1  = lambda x: x**2 - 2
df1 = lambda x: 2*x

root_n, jn, _ = newton(f1, df1, x0=1.5, eps=1e-12, max_iter=2)
print_journal_newton(jn, "Ньютон: f(x) = x^2 - 2, x0 = 1.5")
print(f"приближение = {root_n:.12f}, итераций: {len(jn)}")

exact = math.sqrt(2)
abs_error = abs(root_n - exact)
rel_error = abs_error / exact
print("абсолютная погрешность", abs_error)
print("относительная погрешность", rel_error)



root_n, jn, _ = newton(f1, df1, x0=0.1, eps=1e-12, max_iter=2)
print_journal_newton(jn, "Ньютон: f(x) = x^2 - 2, x0 = 0.1")
print(f"приближение = {root_n:.12f}, итераций: {len(jn)}")

exact = math.sqrt(2)
abs_error = abs(root_n - exact)
rel_error = abs_error / exact
print("абсолютная погрешность", abs_error)
print("относительная погрешность", rel_error)


