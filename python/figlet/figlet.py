import sys
import random
from pyfiglet import Figlet

figlet = Figlet()
list_figlet = figlet.getFonts()


if len(sys.argv) == 1 :
    input = input("Input: ")
    random_font = random.choice(list_figlet)
    figlet.setFont(font=random_font)
    print(figlet.renderText(input))
elif len(sys.argv) == 3:
    if sys.argv[1] == "-f" or sys.argv[1] == "--font" and sys.argv[2] == list_figlet:
        input = input("Input: ")
        figlet.setFont(font=sys.argv[2])
        print(figlet.renderText(input))
    else:
        sys.exit("Invalid usage")
else:
    sys.exit("Invalid usage")


# argv =0 OR 2
#if argv = 0 input in random font
#elif argv = 2 set input to argv font (argv[1] = -f or --font / argv[2] = name of font)
#prompt input
#print output in argv font
#if argv is not -f or --font and argv[2] is not a correct font use sys.exit and an error message

