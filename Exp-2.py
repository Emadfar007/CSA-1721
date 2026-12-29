def water_jug():
    x, y = 0, 0
    while x != 2:
        if x == 0:
            x = 4
        elif y < 3:
            t = min(x, 3-y)
            x -= t
            y += t
        else:
            y = 0
        print(x, y)

water_jug()
