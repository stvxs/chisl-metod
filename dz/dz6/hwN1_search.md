# Домашнее задание: 2 задачи по сравнению кода



## Домашнее задание №1: Поиск элемента — `list` vs `set` vs `dict`

### Условие

Даны три способа проверить, есть ли число в коллекции:
1. `x in list` — линейный поиск.
2. `x in set` — поиск по хеш-таблице.
3. `x in dict` (проверка ключей) — тоже хеш-таблица, но с парами ключ-значение.

Напишите бенчмарк, который для `n = 100, 1_000, 10_000, 100_000` замеряет время **1000 проверок** в каждой из трёх коллекций. Постройте график с лог-шкалой по оси Y и сделайте вывод.

### Требования к сдаче

1. **Скрипт** `hw1_search.py`, который:
   - использует `timeit` с `repeat=5` и берёт минимум;
   - нормирует результат на одну проверку (мкс);
   - выводит таблицу: `n`, время для каждой коллекции, во сколько раз `set` и `dict` быстрее `list`;
   - строит график с тремя линиями, лог-шкалой по Y, легендой, подписями осей и сеткой (`which="both"`);
   - сохраняет график в `hw1_search.png` с `dpi=150, bbox_inches="tight"`.


### Текстовые подсказки

1. **Данные.** Для каждого `n` создайте `data_list = list(range(n))`, `data_set = set(range(n))`, `data_dict = {i: i for i in range(n)}`. Ищите число, которого **нет** в коллекции (например, `-1`) — это худший случай для `list`, и разница будет максимально наглядной.

2. **`timeit` и `globals`.** Строка `stmt` не видит ваши локальные переменные. Передайте их через `globals={"target": target, "data": data_list}`. Без этого получите `NameError`.

3. **Нормировка.** `timeit.repeat(...)` возвращает суммарное время за `number` выполнений. Разделите на `number`, потом умножьте на `1_000_000` — получите микросекунды на одну проверку.

4. **Лог-шкала.** `ax.set_yscale("log")`. Для сетки на мелких делениях — `ax.grid(True, which="both", alpha=0.2)`.

5. **Ожидаемая картина.** `set` и `dict` на лог-шкале будут почти горизонтальными (O(1)), `list` — расти с наклоном (O(n)). Если `list` не растёт — вы ищете существующий элемент, и он находится в начале.

6. **Про `dict` vs `set`.** `set` внутри устроен как `dict` без значений, поэтому асимптотика одинаковая. Разница — в константах: `dict` хранит и ключи, и значения, поэтому чуть больше памяти и микроскопически медленнее. На графике это может быть незаметно — это нормально, упомяните это в выводах.

7. **Про существующий элемент.** Если искать `target = 0`, `list` найдёт его за O(1) (он в начале), и разница с `set` исчезнет. Это важный вывод: сложность `list` — **худший случай** O(n), а не средний.

---

<br>

```python
from pathlib import Path
import timeit

import matplotlib.pyplot as plt


def measure(data, target, number):
    times = timeit.repeat(
        "target in data",
        globals={"target": target, "data": data},
        number=number,
        repeat=5,
    )
    return min(times) / number * 1_000_000


sizes = [100, 1_000, 10_000, 100_000]
target = -1
number = 1_000
results = {"list": [], "set": [], "dict": []}

print(f"{'n':>8} {'list, мкс':>12} {'set, мкс':>12} {'dict, мкс':>12} "
      f"{'list/set':>12} {'list/dict':>12}")
for n in sizes:
    data_list = list(range(n))
    data_set = set(range(n))
    data_dict = {i: i for i in range(n)}

    t_list = measure(data_list, target, number)
    t_set = measure(data_set, target, number)
    t_dict = measure(data_dict, target, number)
    results["list"].append(t_list)
    results["set"].append(t_set)
    results["dict"].append(t_dict)

    print(f"{n:>8} {t_list:>12.4f} {t_set:>12.4f} {t_dict:>12.4f} "
          f"{t_list / t_set:>11.1f}× {t_list / t_dict:>11.1f}×")

fig, ax = plt.subplots(figsize=(9, 5))
for label, marker in zip(results, ("o", "s", "^")):
    ax.plot(sizes, results[label], marker=marker, label=label)

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xticks(sizes, labels=[f"{n:,}".replace(",", " ") for n in sizes])
ax.set_xlabel("Число элементов, n")
ax.set_ylabel("Время одной проверки, мкс")
ax.set_title("Поиск отсутствующего элемента")
ax.grid(True, which="both", alpha=0.2)
ax.legend()
fig.tight_layout()
output = Path(__file__).resolve().parent.parent / "screens" / "hw1_search.png"
output.parent.mkdir(exist_ok=True)
fig.savefig(output, dpi=150, bbox_inches="tight")
plt.close(fig)

print()
print("При поиске -1 список проходит все n элементов: O(n)")
print("У set и dict средняя сложность поиска O(1), поэтому их линии почти горизонтальны")
print("Небольшая разница между set и dict зависит от накладных расходов и условий замера")
print("Если искать 0 в начале списка, поиск завершится на первом элементе: O(1)")
print(f"График сохранён в {output.name}")

# Вывод
# При поиске отсутствующего числа -1 список проверяет все n элементов,
# поэтому время поиска растёт примерно пропорционально n - O(n)
# У set и dict средняя сложность поиска O(1), и время на графике почти постоянно
# При n = 100 000 поиск в set был в 30 015,1 раза быстрее, чем в списке,
# а поиск по ключам dict - в 26 644,5 раза быстрее.
# В этом замере поиск в set оказался немного быстрее, чем в dict
# Если искать 0, список найдёт его на первой позиции за O(1)
```
*График:*

![hw1_search](screens/hwN1_search.png)

*Терминал:*

![hw1_terminal](screens/hwN1_terminal.png)

[hwN1_search.py задания 1](<код py/hwN1_search.py>)

