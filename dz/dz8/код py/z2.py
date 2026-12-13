import math

def bisection(f, a, b, eps=1e-9, max_iter=200):
    """
    Метод половинного деления с журналом итераций.
    
    Возвращает: (корень, журнал, статус)
      статус = 'ok'        — достигнута точность по длине интервала
      статус = 'f_zero'    — f(c) == 0 (точное попадание)
      статус = 'max_iter'  — исчерпан лимит итераций
    """
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError(
            f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}"
        )
    
    journal = []   # список словарей — каждая запись = одна итерация
    
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a
        
        # записываем всё, что нужно для аудита
        journal.append({
            "iter": k,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "length": length,
        })
        
        # условия остановки
        if fc == 0:
            return c, journal, "f_zero"
        if length < eps:
            return c, journal, "ok"
        
        # обновляем интервал
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    
    return c, journal, "max_iter"
def print_journal(journal, title=""):
    if title:
        print(f"\n=== {title} ===")
    print(f"{'k':>3} | {'a':>12} | {'b':>12} | {'c':>12} | "
          f"{'f(c)':>14} | {'b-a':>10}")
    print("-" * 80)
    for row in journal:
        print(f"{row['iter']:>3} | {row['a']:>12.6f} | {row['b']:>12.6f} | "
              f"{row['c']:>12.6f} | {row['f(c)']:>14.3e} | "
              f"{row['length']:>10.2e}")


def f(x):
    return x**3 - 4*x


# Таблица значений на [-3, 3] с шагом 0.5
print("Таблица значений f(x) = x³ − 4x")
print("    x |     f(x)")
for i in range(-6, 7):
    x = i / 2
    print(f"{x:5.1f} | {f(x):8.3f}")

# Локализация
# f(-3) = -15, f(-1) = 3  → корень на [-3, -1]
# f(-1) = 3,  f(1) = -3  → корень на [-1, 1]
# f(1) = -3,  f(3) = 15  → корень на [1, 3]
# Аналитически: x(x - 2)(x + 2) = 0 → x = -2, 0, 2.
intervals = [(-3, -1, -2), (-1, 1, 0), (1, 3, 2)]

print("\nИнтервал | Корень (числ.) | Корень (аналит.) |      |Δ| | Итераций")
for a, b, exact_root in intervals:
    root, journal, status = bisection(f, a, b, eps=1e-8)
    interval = f"[{a}, {b}]"
    print(f"{interval:>8} | {root:14.8f} | {exact_root:16d} | "
          f"{abs(root - exact_root):8.1e} | {len(journal):8d}")

root, journal, status = bisection(f, -3, 3, eps=1e-8)
print_journal(journal, "Бисекция на всём отрезке [−3, 3]")
print(f"корень: {root:.8f},  f(root) = {f(root):.3e},  статус: {status}")
print(f"итераций: {len(journal)}")

# Вывод
# На каждом из интервалов [-3, -1], [-1, 1] и [1, 3] функция меняет знак
# Бисекция нашла корни -2, 0 и 2. Все три совпали с аналитическими, |Δ| = 0

# Для каждого корня понадобилась одна итерация, потому что середина
# соответствующего интервала сразу оказалась корнем
# На всём отрезке [-3, 3] метод остановился на первой итерации
# и вернул x = 0, поскольку середина отрезка равна 0 и f(0) = 0
