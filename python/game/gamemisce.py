while True:
    try:
        level = int(input("Level: "))
    except ValueError:
        continue

    if level > 0:
        int = random.randint(1, level)
        userguess = input("Guess: ")
        guess = int(userguess)
        if guess < 1:
            continue
        elif guess < int:
            print("Too small")
            continue
        elif guess > int:
            print("Too big!")
            continue
        elif guess == int:
            print("Just right!")
            break
