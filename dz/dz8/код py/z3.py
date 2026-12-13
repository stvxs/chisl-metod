import math
from pathlib import Path

import matplotlib.pyplot as plt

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


def f(x):
    return math.exp(x) - 3*x


# Локализация корня
a, b = 0, 1
print(f"f({a}) = {f(a):.6f}, f({b}) = {f(b):.6f}")

accuracies = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
iterations = []
theory = []

print("\n       ε | Итераций | Длина финального интервала | |f(корня)| | Делений | Оценка")
for eps in accuracies:
    root, journal, status = bisection(f, a, b, eps=eps)
    count = len(journal)
    expected = math.ceil(math.log2((b - a) / eps))
    iterations.append(count)
    theory.append(expected + 1)
    print(f"{eps:8.0e} | {count:8d} | {journal[-1]['length']:26.6e} | "
          f"{abs(f(root)):10.3e} | {count - 1:7d} | {expected:6d}")

# График зависимости числа итераций от допуска
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.semilogx(accuracies, theory, "--", color="tab:orange", label="Теория + 1 строка")
ax.semilogx(accuracies, iterations, "o", color="tab:blue", label="Итерации по журналу")
ax.set_xlabel("Допуск ε")
ax.set_ylabel("Число итераций")
ax.set_xticks(accuracies, [f"10$^{{{round(math.log10(eps))}}}$" for eps in accuracies])
ax.invert_xaxis()
ax.grid(True, alpha=0.35)
ax.legend()
fig.tight_layout()
screens = Path(__file__).resolve().parent.parent / "screens"
screens.mkdir(exist_ok=True)
fig.savefig(screens / "z3-grafik.png", dpi=160)
plt.close(fig)

# Вывод
# На отрезке [0, 1] функция меняет знак: f(0) = 1, f(1) ≈ -0.281718
# При уменьшении ε от 1e-2 до 1e-10 число итераций выросло с 8 до 35
# Для всех пяти допусков число делений совпало с теоретической оценкой,
# а итоговая длина интервала оказалась меньше ε
# В журнале на одну итерацию больше, поскольку первая строка
# показывает исходный интервал до первого деления

# При уменьшении ε в 100 раз добавлялось 7, 6, 7 и 7 итераций,
# что согласуется с теорией: log₂(100) ≈ 6.64
# Бисекция гарантированно сходится, потому что для непрерывной функции
# смена знака сохраняется на каждом суженном интервале до попадания в корень
# Метод сходится линейно: каждый шаг уменьшает длину интервала вдвое
