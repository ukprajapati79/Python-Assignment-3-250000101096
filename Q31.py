# Q31: Write a program to insert an element at a specified position in a list.

numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

item = int(input("Enter the element to insert: "))
position = int(input("Enter the index position: "))

if 0 <= position <= len(numbers):
    numbers.insert(position, item)
    print("Updated list:", numbers)
else:
    print("Invalid position.")
