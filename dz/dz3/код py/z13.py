import numpy as np

a = np.random.default_rng(0).normal(size=20)
print("a =", a)

print ("a[a > 0] =", a[a > 0].size) # 9 элементов больше 0
print ("a[(a > -1) & (a < 1)] =", a[(a > -1) & (a < 1)].size) # 15 элементов между -1 и 1
print ("a[[0, 5, 10, 15]] =", a[[0, 5, 10, 15]]) # Индексы элементов с шагом 5: 0, 5, 10, 15
print ("Выбросы:", a[np.abs(a) > 2]) # [-2.32503077]



 
a[a < 0] = 0
print("a занулили:", a) # 11 отриц. стали 0

# print(a[a > 0] & (a < 1)) 
# Ошибка TypeError: ufunc 'bitwise_and' not supported for the input types, 
# and the inputs could not be safely coerced to any supported types according to the casting rule ''safe''
# a[a > 0] & (a < 1) даёт TypeError
# Слева выбираются дробные числа, а справа для каждого элемента получается True или False
# Оператор & не поддерживает дробные числа

print("(a > 0) & (a < 1):", (a > 0) & (a < 1))
# работает, потому что оба сравнения дают 
# True или False, а & обЪединяет их













