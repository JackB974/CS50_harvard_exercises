# Promt user for a fraction and apply .split on it
while True:
    try:
        frac = input("Fraction: ")
        x, y = frac.split("/")
        newx = int(x)
        newy = int(y)
        if newx > newy:
            continue
        else:
            result = (float(newx) / float(newy)) * 100
            percent = round(result)
    except (ValueError, ZeroDivisionError):
        pass
    else:
        break
if percent >= 99:
    print("F")
elif percent <= 1:
    print("E")
else:
    print(f" {percent}%")
