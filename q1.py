string = "python is programming language"

words = string.split()

result = ""

for word in words:
    result += word[:-1] + word[-1].upper() + " "

print("Output:", result.strip())