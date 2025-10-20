fruits ={
    "apple": "130",
    "avocado": "50",
    "banana": "110",
    "cantaloupe": "50",
    "grapefruits": "60",
    "grapes": "90",
    "honeydew melon": "50",
    "kiwifruit": "90",
    "lemon": "15",
    "lime": "20",
    "nectarine": "60",
    "orange": "80",
    "peach": "60",
    "pear": "100",
    "pineapple": "50",
    "plums": "70",
    "strawberries": "50",
    "sweet cherries": "100",
    "tangerine": "50",
    "watermelon": "80",
}

#Input asking for an item
#Loop iterating over the fruit dictionnaries
#output the calories in dictionanries to the fruits in input

item = input("Item: ").lower()
inputitem = 0
for i in fruits:
    if item in fruits:
        inputitem = fruits[item]
#check if items is in the dictionnaries if it is not ignore the code and start over
if item in fruits:
    print(f"Calories: {inputitem}")
