x1, x2, y1, y2 = map(int, input ("Введите x1, x2, y1, y2(координаты на шахматной доске 1 до 8)").split())

if abs(x1 - y1) == abs(x2 - y2) and (x1 != x2 or y1 != y2):
    print("yes")
else:
    print("no")