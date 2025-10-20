text = input("Input: ")
for i in text:
        newtext = text.replace("i", "").replace("a", "").replace("e", "").replace("o", "").replace("u", "").replace("A", "").replace("E", "").replace("I", "").replace("O", "").replace("U", "")

print(f"Output: {newtext}")
