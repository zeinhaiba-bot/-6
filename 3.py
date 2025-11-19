x1, x2, y1, y2 = map(int, input ("Введите x1, x2, y1, y2(координаты на шахматной доске)").split())
if (x1 + y1) % 2 == (x2 + y2) % 2:
    print("yes")
else:
    print("no")