import numpy as np

rng = np.random.default_rng(42)
raw = rng.normal(loc=20, scale=2, size=(30, 4))
raw[7, 2] = 100

# 1
print("raw.shape:", raw.shape) # (30, 4)
print("raw.dtype:", raw.dtype) # float64
print("raw.size:", raw.size) # 120

# 2
bool_maska = np.abs(raw - raw.mean(axis=0)) > 3 * raw.std(axis=0)
print("Выбросы булевой маской:", bool_maska)
print("Сколько их:", bool_maska.sum()) # 1 выброс (один True)

# 3
clean = raw.copy()
clean[bool_maska] = np.nan
print("Выброс вместо 100:", clean[7, 2]) # nan

stolb_mean = np.nanmean(clean, axis=0)
print("Средние по столбцам:", stolb_mean) # [19.56359574 19.65209383 20.16983484 19.99414514]

clean = np.where(bool_maska, stolb_mean, clean)
print("Значение после замены:", clean[7, 2]) # 20.169834839931493

# 4
transponirovanie = clean.T
print("Форма после транспонирования:", transponirovanie.shape) # (4, 30)

back = transponirovanie.T
print("Форма после обратного транспонирования:", back.shape) # (30, 4)
print("Массивы совпадают:", np.array_equal(back, clean)) # True 

# 5
flat = clean.ravel()
print("Форма после ravel:", flat.shape) # (120, )

restored = flat.reshape(30, 4)
print("Форма после reshape:", restored.shape) # (30, 4)
print("Массивы совпадают:", np.array_equal(restored, clean)) # True

# 6
mean = clean.mean(axis=0)
print("Средние по датчикам:", mean) # [19.56359574 19.65209383 20.16983484 19.99414514]

std = clean.std(axis=0)
print("Стандартные отклонения по датчикам:", std) # [1.52880621 1.60600729 1.50580872 1.30311065]


# 7
Norm = (clean - mean) / std
print("Средние после нормировки:", Norm.mean(axis=0)) # [ 4.08562073e-15  5.35220016e-15 -2.22044605e-15 -3.83397018e-15]
print("Стандартные отклонения после нормировки:", Norm.std(axis=0)) # [1. 1. 1. 1.]

# Использовал raw.copy(), чтобы заменить выброс на np.nan в копии и сохранить исходный raw
# Broadcasting сработал при поиске выбросов, замене через np.where и нормировке: каждому столбцу соответствовало своё значение
# При reshape могла возникнуть ошибка, если бы в новой форме было не 120 элементов
# После нормировки средние по датчикам получились близкими к нулю, а стандартные отклонения к единице









