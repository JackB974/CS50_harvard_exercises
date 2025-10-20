import sys

# transform the sys.argv into a csv or txt file
    #first i havae to go into the code (inverse of import?)
    #then i have to copy it
   #finally i have to transform it into a txt or csv file.
if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

elif sys.argv[1].endswith(".py"):
        total_line_of_code = 0
        with open(sys.argv[1], "r") as file:
            for line in file:
                line_strip_white = line.rstrip().lstrip()

                if line_strip_white.startswith("#"):
                    continue
                elif line_strip_white == "":
                    continue
                else:
                    total_line_of_code += 1

            print(total_line_of_code)
else:
   raise FileNotFoundError ("Not a Python file")


