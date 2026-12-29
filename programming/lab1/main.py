import math

n = int(input('Введите количество резервуаров N: '))

r = list()
h = list()

for i in range(n):
    r.append(float(input(f'Введите радиус R{i+1}: ')))

for i in range(n):
    h.append(float(input(f'Введите уровень H{i+1}: ')))
