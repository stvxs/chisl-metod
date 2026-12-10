import numpy as np

v = np.arange(5)
print("v[:, None]:", v[:, None].shape)
# v[:, None] добавляет ось в конце, поэтому получается столбец формы (5, 1)

print("v[None, :]:", v[None, :].shape)
# v[None, :] добавляет ось в начале — получается строка формы (1, 5)

print("np.squeeze(v[:, None]):", np.squeeze(v[:, None]).shape)
# np.squeeze(v[:, None]) убирает ось длины 1 — получается массив формы (5,)


z = np.arange(6).reshape(2, 3).T
# .T меняет строки и столбцы местами — форма (2, 3) становится (3, 2)
print("z:", z)
print("z.shape:", z.shape)

x = v[:, None] + v[None, :]
# v[:, None] + v[None, :] даёт таблицу сложения чисел от 0 до 4 формы (5, 5)
print("x:", x)
print("x.shape:", x.shape)


