import numpy as np

# Task 1


print("--- Задание 1 ---")

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)


# Task 2


print("\n--- Задание 2 ---")

print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Массив в обратном порядке:", hours[::-1])


# Task 3


print("\n--- Задание 3 ---")

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18]
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)

print("Значение из второй строки и третьего столбца:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("Центральный фрагмент 2x2:\n", temperatures[0:2, 1:3])


# Task 4


print("\n--- Задание 4 ---")

matrix = np.arange(1, 26).reshape(5, 5)

print("Первые три строки:\n", matrix[:3])
print("shape:", matrix[:3].shape)

print("Последние две строки:\n", matrix[-2:])
print("shape:", matrix[-2:].shape)

print("Первые два столбца:\n", matrix[:, :2])
print("shape:", matrix[:, :2].shape)

print("Фрагмент из строк с индексами 1–3 и столбцов 2–4:\n", matrix[1:4, 2:5])
print("shape:", matrix[1:4, 2:5].shape)

print("Угловой блок 2×2 в правом нижнем углу:\n", matrix[-2:, -2:])
print("shape:", matrix[-2:, -2:].shape)


# Task 5


print("\n--- Задание 5 ---")

changed_hours = hours.copy()
# Заменяем элементы с индексами 2–4 на 99
changed_hours[2:5] = 99
# Заменяем каждый второй элемент (начиная с первого, т.е. с индекса 0) на -1
changed_hours[::2] = -1

print("changed_hours:", changed_hours)
print("Исходный hours:", hours)
# Комментарий: .copy() нужен, чтобы создать независимый массив. 
# Если бы мы написали changed_hours = hours, то обе переменные ссылались бы на один и тот же объект в памяти, 
# и изменение changed_hours привело бы к изменению hours.

changed_matrix = matrix.copy()
# Заменяем всю вторую строку на нули
changed_matrix[1, :] = 0
# Заменяем последний столбец на -1
changed_matrix[:, -1] = -1
# Заменяем центральный блок 3×3 (индексы строк и столбцов 1–3) на 100
changed_matrix[1:4, 1:4] = 100

print("changed_matrix:\n", changed_matrix)
print("Исходный matrix:\n", matrix)


# Task 6


print("\n--- Задание 6 ---")

numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)

# Комментарий: reshape(3, 4) работает, потому что в массиве numbers 12 элементов, 
# а 3 * 4 = 12. reshape(5, 3) выдаст ошибку, так как 5 * 3 = 15, 
# а элементов всего 12 — их количество должно совпадать.'''