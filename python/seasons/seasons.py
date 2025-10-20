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
    minutes_in_words = p.number_to_words(minutes)
    replace_and = minutes_in_words.replace(" and", "")
    replace_point_zero = replace_and.replace("point zero", "")
    final = replace_point_zero.capitalize()
    print(f"{final}minutes")


def get_date():
    birth_date = input("Date of Birth: ")
    if matches := re.search(r"(\d+)-(\d+)-(\d+)", birth_date):
        year = int(matches.group(1))
        month = int(matches.group(2))
        day = int(matches.group(3))
    else:
        sys.exit("Invalid date")
    return (year, month, day)




if __name__ == "__main__":
    main()
