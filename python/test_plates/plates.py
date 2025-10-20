import string

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    #loop which iterates over a string c (palte number)
    #First two character must be letters
    #plate number msut be between 2 and 6 charac
    #no number in middle only in end ==> if last char is a number true
    #no space, periods or puctuation
    if lenght(s):
        first_two = s[0:2]
        if first_two.isalpha():
            for i in range(len(s) - 1):
                if s[i] in string.punctuation:
                    return False
                elif s[i].isnumeric() and s[i + 1].isalpha():
                    return False
                elif s[i] == "0" and s[i + 1].isnumeric():
                    return False
            return True

               #elif s[i].isalpha() or s[i].isnumeric():
                    #return True
                #elif s[i].isnumeric and s[i +1].isalpha:
                    #return False

def lenght(s):
      if len(s) >= 2 and len(s) <= 6:
          return True



if __name__ == "__main__":
    main()
