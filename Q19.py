# Q19: Write a program to count the frequency of each character in a string.

text = input("Enter a string: ")

for character in dict.fromkeys(text):
    print(repr(character), ":", text.count(character))
