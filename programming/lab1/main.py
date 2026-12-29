import math

n = int(input('Введите количество резервуаров N: '))

r = list()
h = list()

for i in range(n):
    r.append(float(input(f'Введите радиус R{i+1}: ')))

for i in range(n):
    h.append(float(input(f'Введите уровень H{i+1}: ')))

v = 0

for i in range(n):
    v_segment = math.pi * (h[i] ** 2) * (r[i] - h[i] / 3)
    v += v_segment

print(f'Суммарный объем горючего: {v:.4f}')
