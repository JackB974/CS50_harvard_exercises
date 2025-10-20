for i in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        z = x + y
        try:
            user = user_prompt(f"{x} + {y} = ")
            if user == z:
                score += 1
                continue
            elif user != z:
                print("EEE")
                j = 0
                while j < 2:
                    if user != z:
                        user = user_prompt(f"{x} + {y} = ")
                    elif user == z:
                        score += 1
                        break
                    print("EEE")
                    j += 1
                score -= 1
        except ValueError:
            k = 0
            for k in range (2)
                print("EEE")
                user = user_prompt(f"{x} + {y} = ")
            score -= 1
        elif user = z:
            score += 1
        continue


        i += 1
        print(f"Score: {score}")
        sys.exit()


elif user.isalpha():
                print("alpha")

        except ValueError:
            print("EEE")
            k = 0
            while k < 2:
                if user == z:
                    score += 1
                    break
                else:
                    print("EEE")
                    user = user_prompt(f"{x} + {y} = ")
                k += 1



def user_prompt(prompt):
     while True:
        try:
           return int(input(prompt))
        except ValueError:
