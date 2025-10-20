import random
import sys


def main():
    level = get_level()
    i = 0
    score = 0
    for i in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        z = x + y
        i += 1
        user = input(f"{x} + {y} = ")
        if user.isalpha():
            j = 0
            while j < 2:
                if user.isdigit() == z:
                    score += 1
                    break
                else:
                    print("EEE")
                    user = input(f"{x} + {y} = ")
                j += 1
            if user.isalpha():
                print(f"{x} + {y} = {z}")

        elif int(user) == z:
            score += 1
            continue
        elif int(user) != z:
            j = 0
            while j < 2:
                if int(user) == z:
                    score += 1
                    break
                else:
                    print("EEE")
                    user = input(f"{x} + {y} = ")
                j += 1
            if int(user) != z:
                print(f"{x} + {y} = {z}")


    print(f"Score: {score}")
    sys.exit()


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if 0 < level < 4:
                return level
        except ValueError:
            pass


def generate_integer(level):
    while True:
        try:
            if level == 1:
                return random.randint(0, 9)
            elif level == 2:
                return random.randint(10, 99)
            elif level == 3:
                return random.randint (100, 999)
        except:
            raise ValueError(level < 1 or level > 3)




if __name__ == "__main__":
    main()
