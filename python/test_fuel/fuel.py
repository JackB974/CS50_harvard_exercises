# Promt user for a fraction and apply .split on it
def main():
    fraction = input("Fraction: ")
    p = convert(fraction)
    final = gauge(p)
    print(final)


def convert(fraction):
    while True:
        try:
            x, y = fraction.split("/")
            newx = int(x)
            newy = int(y)
            if newx > newy:
                continue
            else:
                result = (float(newx) / float(newy)) * 100
                percent = round(result)
                return percent
        except (ValueError, ZeroDivisionError):
            pass
        break

def gauge(percentage):
    if percentage >= 99:
        return "F"
    elif percentage <= 1:
        return "E"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
