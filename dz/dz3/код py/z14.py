import numpy as np

X = np.random.default_rng(1).normal(size=(100, 3))

print("Среднее:", X.mean(axis=0)) # [ 0.07489377 -0.0617363  -0.32146853]
print("Стандарт.отклонение:", X.std(axis=0)) # [0.95348791 0.88033032 0.88485686]


X_norm = (X - X.mean(axis=0)) / X.std(axis=0)
print("Нормирование:", X_norm)

print("X_norm Среднее:", X_norm.mean(axis=0))
print("X_norm Стандарт.отклонение:", X_norm.std(axis=0))

# дальше не понял 
# Затем посчитайте матрицу попарных евклидовых расстояний между строками: 
# D[i, j] = ||X_norm[i] - X_norm[j]|| — через broadcasting в одну строку, 
# без цикла. Проверьте, что D.shape = (100, 100), диагональ ≈ 0, матрица симметрична.


      






