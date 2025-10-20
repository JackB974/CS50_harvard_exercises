expression = input("Expression: ").strip()


if '+' in expression:
    x, y, z = expression.split(" ")
    result = float(x) + float(z)
    print(f"{result:.1f}")

elif '-' in expression:
    x, y, z = expression.split(" ")
    result = float(x) - float(z)
    print(f"{result:.1f}")

elif '*' in expression:
    x, y, z = expression.split(" ")
    result = float(x) * float(z)
    print(f"{result:.1f}")

elif '/' in expression:
    x, y, z = expression.split(" ")
    result = float(x) / float(z)
    print(f"{result:.1f}")
