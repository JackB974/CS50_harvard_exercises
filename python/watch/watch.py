import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if s.startswith("<iframe"):
        if matches := re.search(r"(https?://)(?:www\.)?(youtube\.com/embed/)([^\"]+)", s):
            shorten_URL = matches.group(2).replace("youtube.com/embed/", "youtu.be/")
            return(f"https://{shorten_URL}{matches.group(3)}")
    else:
        return None

if __name__ == "__main__":
    main()
