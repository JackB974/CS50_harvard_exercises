# prompt an answer from use
answer = input("What is the answer to the great question of life, the universe, and everything? ").strip().lower()

# answer from computer yes or no
if answer == "42" or answer == "forty-two" or answer == "forty two":
    print("Yes")
else:
    print("No")
