import sys
import csv

#supprimer "" and split at ,

names = []

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
elif sys.argv[1].endswith(".csv") and sys.argv[2].endswith(".csv"):
    with open(sys.argv[1], "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            last, first = row["name"].split(", ")
            house = row["house"]
            name_dict = {}
            name_dict["last"] = last
            name_dict["first"] = first
            name_dict["house"] = house
            names.append(name_dict)

        with open(sys.argv[2], "w") as file: #also tried "a" doesn't work
            writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for name_dict in names: #tried sorted, don't work
                writer.writerow({"first": name_dict["first"], "last": name_dict["last"], "house": name_dict["house"]})

    sys.exit()

#tried capitalze doesn't work / tried renaming headers, doesn't work
