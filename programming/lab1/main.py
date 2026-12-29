import math

n = int(input('Введите количество резервуаров N: '))

r = list()
h = list()

for i in range(n):
    r.append(float(input(f'Введите радиус R{i+1}: ')))
