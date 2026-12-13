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
output = Path(__file__).resolve().parent.parent / "screens" / "hwN1_search.png"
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