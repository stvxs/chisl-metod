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
