import numpy as np

a = np.arange(24)

q = a.reshape(4, 6)
print("q.shape:", q.shape)
print("Данные совпадают:", np.array_equal(a, q.ravel()))

w = q.reshape(2, 3, 4)
print("w.shape:", w.shape)
print("Данные совпадают:", np.array_equal(a, w.ravel()))

e = w.reshape(2, 2, 6)
print("e.shape:", e.shape)
print("Данные совпадают:", np.array_equal(a, e.ravel()))

r = e.reshape(24)
print("r.shape:", r.shape)
print("Данные совпадают:", np.array_equal(a, r.ravel()))

# В этом примере reshape использует ту же память: числа лежат подряд,
# и для новой формы достаточно изменить шаги по осям (strides)

# Копия нужна, когда такими шагами нельзя прочитать 
# элементы исходного массива в порядке, который требуется для новой формы



