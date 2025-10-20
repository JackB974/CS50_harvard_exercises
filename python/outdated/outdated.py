alpha_months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

#loop
    #prompt user for a date
    #split (def split()??)
    #chekc with conditional if the date is in a god format
    #
def main():
    while True:
        date = input("Date: ")
        if valid_date(date):
            new_date = valid_date(date)
            print(new_date)
            break
        else:
            continue

def valid_date(date):
    date = date.strip()
    if date.startswith('"') and date.endswith('"'):
            date = date[1:-1]
    for i in range(len(date)):
        if date[i] == "/":
            month, day, year = date.split("/")
            if month.isdigit():
                new_month = int(month)
                new_day = int(day)
                new_year = int(year)
                if 0 < new_month < 13 and 0 < new_day < 32:
                    return(f"{new_year}-{new_month:02}-{new_day:02}")

        elif date[i] == ",":
            month_day, year = date.split(", ")
            month, day = month_day.split(" ")
            if month.isalpha():
                new_day = int(day)
                new_year = int(year)
                if 0 < new_day < 32:
                    for i in range(len(alpha_months) - 1):
                        if month.capitalize() == alpha_months[i]:
                            new_month = i + 1
                    return(f"{new_year}-{new_month:02}-{new_day:02}")

main()
