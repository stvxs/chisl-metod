# 2. Проверьте, что матрица невырождена: 
# вычислите det A, rank(А), cond(A).

import numpy as np


A = np.array([
    # np.array - списки в массив
    # не целые числа т.к., возможны дроби
    # поэтому дробные числа
    [1.0, 2.0, 3.0, 4.0],
    [2.0, 3.0, 4.0, 1.0],
    [3.0, 4.0, 1.0, 2.0],
    [4.0, 1.0, 2.0, 3.0],
])

# np.linalg ф-ции алгебры
# det(A) - считает определитель
print("det(A) =", np.linalg.det(A))
# matrix_rank(A) - ранг
print("rank(A) =", np.linalg.matrix_rank(A))
# cond(A) - число обусловленности
print("cond(A) =", np.linalg.cond(A))
