# Christmas Lights Kata 2

grid = [[0]*1000 for _ in range(1000)]

def turn_on(x1, y1, x2, y2):
    for y in range(y1, y2+1):
        for x in range(x1, x2+1):
            grid[y][x] += 1

def turn_off(x1, y1, x2, y2):
    for y in range(y1, y2+1):
        for x in range(x1, x2+1):
            grid[y][x] = max(0, grid[y][x] - 1)

def toggle(x1, y1, x2, y2):
    for y in range(y1, y2+1):
        for x in range(x1, x2+1):
            grid[y][x] += 2


turn_on(887, 9, 959, 629)
turn_on(454, 398, 844, 448)

turn_off(539, 243, 559, 965)
turn_off(370, 819, 676, 868)
turn_off(145, 40, 370, 997)
turn_off(301, 3, 808, 453)

turn_on(351, 678, 951, 908)

toggle(720, 196, 897, 994)
toggle(831, 394, 904, 860)

total = sum(sum(row) for row in grid)
print("Il y a", total, "de luminosité totale")
