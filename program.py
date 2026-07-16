file = open("sample.txt", "r")

text = file.read()

lines = text.split("\n")
words = text.split()
characters = len(text)

print("number of lines:", len(lines))
print("number of words:", len(words))
print("number of characters:", characters)

file.close()