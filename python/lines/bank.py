def main():
    h = input("Greeting: ").strip().lower()
    greeting = value(h)
    print(f"${greeting}")

def value(greeting):
    if greeting.startswith("hello"):
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()
