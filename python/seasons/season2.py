from datetime import date
import re
import sys
import inflect

#ask date of birht format = yyyy-mm-dd
#if incorrect format print invalid date and sys.Exit
p = inflect.engine()

def main():

    year, month, day = get_date()
    birth_day = date(year, month, day)
    today = date.today()
    total_time = today - birth_day
    minutes = total_time.total_seconds() / 60 # to extract the total minutes
    words = p.number_to_words(minutes)
    print(f"{words} minutes")


def get_date():
    birth_date = input("Date of Birth: ")
    if matches := re.search(r"(\d+)-(\d+)-(\d+)", birth_date):
        year = int(matches.group(1))
        month = int(matches.group(2))
        day = int(matches.group(3))
    else:
        print("Invalid date")
        sys.exit()
    return (year, month, day)




if __name__ == "__main__":
    main()
