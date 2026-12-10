import numpy as np

X = np.random.default_rng(42).normal(size=(5, 3))

print("X.mean(axis=0):", X.mean(axis=0))
print("X.mean(axis=0).shape:", X.mean(axis=0).shape)

print("X.mean(axis=0, keepdims=True):", X.mean(axis=0, keepdims=True))
print("X.mean(axis=0, keepdims=True).shape:", X.mean(axis=0, keepdims=True).shape)

print("X - X.mean(axis=0):", X - X.mean(axis=0))
print("X - X.mean(axis=0).shape:", (X - X.mean(axis=0)).shape)

print("X - X.mean(axis=0, keepdims=True):", X - X.mean(axis=0, keepdims=True))
print("X - X.mean(axis=0, keepdims=True).shape:", (X - X.mean(axis=0, keepdims=True)).shape)

print("X.std(axis=1):", X.std(axis=1))
print("X.std(axis=1, keepdims=True):", X.std(axis=1, keepdims=True))

XX = (X - X.mean(axis=1, keepdims=True)) / X.std(axis=1, keepdims=True)

print("XX.mean(axis=1):", XX.mean(axis=1))
print("XX.std(axis=1):", XX.std(axis=1))

# keepdims=True сохраняет ось длины 1 
# Для расчётов по строкам форма меняется с (5,) на (5, 1)
# Из=за такой формы из каждой строки вычитается её среднее,
# а затем результат делится на её стандартное отклонение(std)
# После нормировки среднее каждой строки близко к 0, 
# а стандартное отклонение к 1