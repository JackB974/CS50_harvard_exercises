import random
import sys

def main():
    while True:
        level = is_int("Level: ")
        if level > 0:
            random_number = random.randint(1, level)
            while True:
                guess = is_int("Guess: ")
                if guess < 1:
                    continue
                elif guess < random_number:
                    print("Too small!")
                elif guess > random_number:
                    print("Too large!")
                else:
                    print("Just right!")
                    sys.exit()
        elif level < 1:
            continue


def is_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            pass


main()
