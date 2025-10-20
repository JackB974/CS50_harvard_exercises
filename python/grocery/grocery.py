import sys

grocery_dict = {}

while True:
    try:
        new_item = input().upper()
        if new_item in grocery_dict:
            grocery_dict[new_item] += 1
        else:
            grocery_dict[new_item] = 1

    except EOFError:
        sorted_dict = (sorted(grocery_dict.items()))
        for element in sorted_dict:
            print(element[1], element[0])
        sys.exit()

