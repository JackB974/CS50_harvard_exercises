import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    um = re.findall(r"\bum\b", s, re.IGNORECASE) # return a list of matches
    total_counter = 0
    for _ in range(len(um)):
        total_counter += 1
    return total_counter


if __name__ == "__main__":
    main()
