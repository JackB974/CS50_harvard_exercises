import sys
import requests


# Only get BPI USD dict
# multiply sys.argv[1] by rate_float
#show the result with a ","
#here i got dict into dict/ How can i get only 1 dict and put it in my list USD of dict

BPI_list =[]

if len(sys.argv) != 2:
         sys.exit("Missing command-line argument")
else:
    try:
        request = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        o = request.json()
        BPI_list.append(o["bpi"])
        for currency in BPI_list :
             USD = currency["USD"]
             rate = USD["rate_float"]
             conversion = float(sys.argv[1]) * rate
             print(f"${conversion:,}")



    except requests.RequestException:
        sys.exit("Request exception")




