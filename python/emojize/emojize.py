import emoji

input = input("Input: ")
print(emoji.emojize("Output: " + input, language='alias')) # language='alias' is a function of the emoji module which recognize aliases.
