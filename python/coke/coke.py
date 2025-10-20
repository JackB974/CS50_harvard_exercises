# print amount due :50
#print insert coin input
#substract this amount to the amount due
#print the new amount
#print insert coin
# repeat until either everything is paid or change is due

due = 50
insert = 0
total_insert = 0
print(f"Amount Due: {due}")
while True:
    if due > 0:
        insert = int(input("Insert Coin: "))
        total_insert += insert
        if insert == 25 or insert == 10 or insert == 5:
            due -= insert
            if due > 0:
                print(f"Amount Due: {due}")
        else:
            print(f"Amount Due: {due}")
    elif due == 0:
        print("Change Owed: 0")
        break
    elif insert > due:
        change = total_insert - 50
        print(f"Change Owed: {change}")
        break
