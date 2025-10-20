def main():
    time = input("What time is it? ")
    newtime = convert(time)
    if 7.00 <= newtime <= 8.00:
        print("Breakfast time")
    elif 12.00 <= newtime <= 13.00:
        print("Lunch time")
    elif 18.00 <= newtime <= 19.00:
        print("Dinner time")



def convert(time):
    hours, minutes  = time.split(":")
    minute = float(minutes) / 60
    hour = float(hours) + minute
    return hour

if __name__ == "__main__":
    main()

