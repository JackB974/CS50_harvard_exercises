import csv
from tabulate import tabulate
import sys

menu = []

if len(sys.argv) < 2:
    sys.exit("Too fex command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
elif sys.argv[1].endswith(".csv"):
    with open(sys.argv[1]) as file:
        reader = csv.reader(file)
        for row in reader:
            menu.append({"Pizzas": row[0], "Size 1": row[1], "Size 2": row[2]})
    print(tabulate(menu, headers="firstrow", tablefmt="grid"))
else:
    raise FileNotFoundError("Not a csv file")
