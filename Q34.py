# Q34: Write a program to delete an element from a specified index using pop().

numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

position = int(input("Enter the index to remove: "))

if -len(numbers) <= position < len(numbers):
    removed = numbers.pop(position)
    print("Removed element:", removed)
    print("Updated list:", numbers)
else:
    print("Invalid index.")
