import validators

def main():
    print(valid_email(input("What's your email address? ")))

def valid_email(email):
    valid_email = validators.email(email)
    if valid_email == True:
        return ("Valid")
    else:
        return ("Invalid")

main()
