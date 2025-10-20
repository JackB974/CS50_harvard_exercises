def main():
    text = input("Input: ")
    new_text = shorten(text)
    print(f"Output: {new_text}")

def shorten(word):
    for _ in word:
            newtext = word.replace("i", "").replace("a", "").replace("e", "").replace("o", "").replace("u", "").replace("A", "").replace("E", "").replace("I", "").replace("O", "").replace("U", "")
            return newtext

if __name__ == "__main__":
    main()
