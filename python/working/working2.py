import re
import sys


conversion_hour_PM = {
    "12": "12",
    "1": "13",
    "2": "14",
    "3": "15",
    "4": "16",
    "5": "17",
    "6": "18",
    "7": "19",
    "8": "20",
    "9": "21",
    "10": "22",
    "11": "23",
}

conversion_hour_AM = {
    "12": "00",
    "1": "01",
    "2": "02",
    "3": "03",
    "4": "04",
    "5": "05",
    "6": "06",
    "7": "07",
    "8": "08",
    "9": "09",
    "10": "10",
    "11": "11",
}

def main():
    print(convert(input("Hours: ")))


def convert(s):
    if twelve_hour_format := re.search(r"^([0-9\:?]+)(\ \w+)(\ to\ )([0-9\:?]+)(\ \w+)$", s):
        hour1 = twelve_hour_format.group(1).replace(":00", "")
        hour2 = twelve_hour_format.group(4).replace(":00", "")
        hour01 = int(hour1)
        hour02 = int(hour2)
        if 0 < hour01 < 13 and 0 < hour02 < 13:
            if "PM" in twelve_hour_format.group(2):
                for _ in conversion_hour_PM:
                    if hour1 in conversion_hour_PM:
                        hour1 = conversion_hour_PM[hour1]
            elif "PM" in twelve_hour_format.group(5):
                for _ in conversion_hour_PM:
                    if hour2 in conversion_hour_PM:
                         hour2 = conversion_hour_PM[hour2]
            elif "AM" in twelve_hour_format.group(2):
                for _ in conversion_hour_AM:
                    if hour1 in conversion_hour_AM:
                        hour1 = conversion_hour_AM[hour1]
            elif "AM" in twelve_hour_format.group(5):
                for _ in conversion_hour_AM:
                    if hour2 in conversion_hour_AM:
                        hour2 = conversion_hour_AM[hour2]
        else:
            raise(ValueError)

        return (f"{hour1}:00 to {hour2}:00")
    else:
        raise(ValueError)



if __name__ == "__main__":
    main()
