total_name = []

while True:
    try:
        names = input("Name: ")
        total_name.append(names)
    except EOFError:
        print("\n")
        if len(total_name) == 1:
            print(f"Adieu, adieu, to {names}")
        elif len(total_name) == 2:
            adieu = " and ".join(total_name)
            print(f"Adieu, adieu, to {adieu}")
        elif len(total_name) > 2:
            last_two = total_name[-2:]
            last_two_join = ", and ".join(last_two)
            first_names = total_name[0:-2]
            first_names_join = ", ".join(first_names)
            final_adieu = first_names_join + ", " + last_two_join
            print(f"Adieu, adieu, to {final_adieu}")
        break

