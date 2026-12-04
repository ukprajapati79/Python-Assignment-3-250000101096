# Q32: Write a program to append five elements to an existing list.


numbers = []
for i in range(5):
    value = input(f"Enter element {i + 1}: ")
    numbers.append(value)

print("List after appending:", numbers)
