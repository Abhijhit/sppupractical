string = "python is programming language"

words = string.split()

for word in words:
    print(word[:-1] + word[-1].upper(), end=" ")