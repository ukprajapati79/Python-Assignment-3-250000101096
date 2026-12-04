# Q47: Write a program to count the occurrences of a given element in a tuple using count().

values = (10, 20, 10, 30, 10, 40, 20)
item = int(input("Enter an element to count: "))

print("Tuple:", values)
print("Occurrences:", values.count(item))
