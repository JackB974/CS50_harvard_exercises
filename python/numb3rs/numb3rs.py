import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))
    sys.exit()

def validate(ip):
    if check := re.search(r"^(\d+)\.(\d+)\.(\d+)\.(\d+)$", ip):
        group1, group2, group3, group4 = check.groups()
        if 0 <= int(group1) <= 255 and 0 <= int(group2) <= 255 and 0 <= int(group3) <= 255 and 0 <= int(group4) <= 255:
            return True

        else:
            return False
    else:
        return False



if __name__ == "__main__":
    main()
