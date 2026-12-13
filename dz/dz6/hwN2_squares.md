# Домашнее задание: 2 задачи по сравнению кода

## Домашнее задание №2: Три способа создать список квадратов — время и память

### Условие

Создайте список квадратов чисел `0..N-1` тремя способами:
1. Цикл с `append`.
2. Списочное включение (list comprehension).
3. `list(map(lambda i: i*i, range(N)))`.

Для `N = 50_000, 200_000, 800_000` измерьте **время** (`timeit`) и **пиковую память** (`tracemalloc`). Постройте дашборд из двух графиков рядом: время (линии с маркерами) и память (группированные столбцы). Сделайте вывод.

### Требования к сдаче

1. **Скрипт** `hw2_squares.py`, который:
   - для каждого `N` и каждого способа замеряет время через `timeit.repeat(..., number=1, repeat=5)` и берёт `min`;
   - для каждого `N` и каждого способа замеряет пиковую память через `tracemalloc` (выполняя тот же код через `exec`);
   - строит `fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))`: на `ax1` — линии времени, на `ax2` — группированные столбцы памяти;
   - на `ax2` подписывает ось X как `N=50000`, `N=200000`, `N=800000` (а не 0, 1, 2);
   - сохраняет дашборд в `hw2_squares.png` с `dpi=150, bbox_inches="tight"`.
2. **Файл `hw2_analysis.md`** (5–7 предложений) с ответами:
   - Почему пиковая память у всех трёх способов почти одинаковая?
   - Почему list comprehension быстрее цикла с `append`?
   - Почему `map + lambda` обычно медленнее list comprehension?
   - Что изменилось бы по памяти, если бы мы создавали **генератор**, а не список?


### Текстовые подсказки

1. **Три фрагмента для `timeit`.** Подготовьте три строки: `"out = []\nfor i in range(N):\n    out.append(i*i)"`, `"out = [i*i for i in range(N)]"`, `"out = list(map(lambda i: i*i, range(N)))"`. Многострочный код в `timeit` допустим, но отступы должны быть корректными.

2. **`number=1` для времени.** Создание списка на 800 тысяч элементов — не микрооперация. Повторять её 1000 раз внутри одного замера не нужно: `number=1` достаточно, а `repeat=5` даст пять независимых замеров, из которых берётся `min`.

3. **`tracemalloc` — последовательность.** `tracemalloc.start()` → выполнить код → `current, peak = tracemalloc.get_traced_memory()` → `tracemalloc.stop()`. Вам нужен `peak` — пиковая память. Перевод в МБ: делить на `1024 * 1024`.

4. **`exec` для памяти.** `timeit` выполняет строку сам, а `tracemalloc` — нет. Выполните ту же строку через `exec(stmt, {"N": N})`. `exec` не возвращает значение, но нам нужен только факт создания списка — этого достаточно.

5. **Дашборд.** `fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))`. На `ax1` — `ax1.plot(N_values, times, "o-", label=...)` для каждого способа. На `ax2` — группированные столбцы: `x = range(len(N_values))`, `width = 0.25`, сдвиг `(i - 1) * width` для i-го способа.

6. **Подписи оси X для столбцов.** После `ax2.bar(...)`: `ax2.set_xticks(list(x))` и `ax2.set_xticklabels([f"N={N}" for N in N_values])`. Без этого на оси X будут 0, 1, 2 вместо размеров.

7. **Ожидаемая память.** Все три способа дадут **примерно одинаковую** пиковую память: результат — один и тот же список на N `int`. Промежуточные объекты (`append`-вызовы, lambda-вызовы) краткоживущие и почти не влияют на пик. Это ключевой вывод: память определяется **результатом**, а не способом его получения.

8. **Ожидаемое время.** List comprehension обычно быстрее всех: цикл на уровне C без вызовов `append`. `map + lambda` проигрывает из-за накладных расходов на вызов lambda для каждого элемента. Ручной цикл с `append` — медленнее comprehension из-за метода `append`, вызываемого N раз.

9. **Про генератор (для анализа).** Если заменить список на генератор (`(i*i for i in range(N))`), пиковая память упадёт до константы (несколько сотен байт) — элементы вычисляются по требованию. Но время `sum(gen)` будет сопоставимо с циклом, потому что генератор тоже интерпретируется поэлементно.

10. **Формулировка вывода.** В конце скрипта — `print(...)` с тремя пунктами: (а) по памяти все способы равны, потому что результат одинаковый; (б) list comprehension быстрее из-за отсутствия вызовов `append`; (в) `map + lambda` медленнее из-за накладных расходов на lambda.

---

<br>

```python
from pathlib import Path
import timeit
import tracemalloc

import matplotlib.pyplot as plt


N_values = [50_000, 200_000, 800_000]
methods = {
    "Цикл с append": "out = []\nfor i in range(N):\n    out.append(i * i)",
    "Списочное включение": "out = [i * i for i in range(N)]",
    "map + lambda": "out = list(map(lambda i: i * i, range(N)))",
}

times = {name: [] for name in methods}
peaks = {name: [] for name in methods}

print(f"{'N':>8}  {'Способ':<23} {'Время, мс':>10} {'Пик, МиБ':>10}")
for N in N_values:
    for name, stmt in methods.items():
        series = timeit.repeat(stmt, globals={"N": N}, number=1, repeat=5)
        elapsed = min(series) * 1_000

        namespace = {"N": N}
        tracemalloc.start()
        try:
            exec(stmt, namespace)
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        del namespace
        peak_mib = peak / (1024 * 1024)

        times[name].append(elapsed)
        peaks[name].append(peak_mib)
        print(f"{N:>8}  {name:<23} {elapsed:>10.3f} {peak_mib:>10.3f}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

x = range(len(N_values))
width = 0.25
for i, name in enumerate(methods):
    ax1.plot(N_values, times[name], "o-", label=name)
    positions = [position + (i - 1) * width for position in x]
    ax2.bar(positions, peaks[name], width, label=name)

ax1.set_title("Время создания списка")
ax1.set_xlabel("Количество элементов, N")
ax1.set_ylabel("Время, мс")
ax1.set_xticks(N_values)
ax1.grid(True, alpha=0.25)
ax1.legend()

ax2.set_title("Пиковая память")
ax2.set_xlabel("Размер списка")
ax2.set_ylabel("Пиковая память, МиБ")
ax2.set_xticks(list(x))
ax2.set_xticklabels([f"N={N}" for N in N_values])
ax2.set_axisbelow(True)
ax2.grid(True, axis="y", alpha=0.25)
ax2.legend()
fig.tight_layout()
output = Path(__file__).resolve().parent.parent / "screens" / "hwN2_squares.png"
output.parent.mkdir(exist_ok=True)
fig.savefig(output, dpi=150, bbox_inches="tight")
plt.close(fig)

print()
print(f"График сохранён в {output.name}")
print("1. Пиковая память близка: каждый способ хранит список из N квадратов")
print("2. Списочное включение обычно выигрывает у цикла за счёт добавления без вызова append")
print("3. map + lambda вызывает Python-функцию для каждого числа, что добавляет накладные расходы")

# Вывод
# Списочное включение оказалось самым быстрым при всех трёх размерах списка
# При N = 800 000 оно заняло 54,568 мс, цикл с append - 68,899 мс,
# а map + lambda - 85,890 мс
# Списочное включение добавляет элементы без отдельного вызова append
# на каждой итерации, а map + lambda вызывает функцию для каждого числа
# Пиковая память почти одинакова у всех способов, потому что каждый хранит
# список из N квадратов. При N = 800 000 она составила 30,786 МиБ
# Если использовать генератор и обрабатывать квадраты по одному,
# дополнительная память под последовательность будет O(1)
```

*График:*

![hwN2_squares](screens/hwN2_squares.png)

*Терминал:*

![hwN2_terminal](screens/hwN2_terminal.png)

[hwN2_squares.py задания 2](<код py/hwN2_squares.py>)

[Анализ задания 2](hwN2_analysis.md)



