import math

length = 30
height = 10

for y in range(height):
    for x in range(length):
        # Формируем синусоидальную волну
        wave_y = int((math.sin(x * 0.5) + 1) * (height - 1) / 2)
        if wave_y == y:
            print('~', end='')
        else:
            print(' ', end='')
    print()