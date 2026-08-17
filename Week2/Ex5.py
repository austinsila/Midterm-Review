# Assignment 5: List insert() Method
# Objective: Learn how to insert elements at specific positions in a list using insert().

#     1.    Create a list named numbers containing the integers 1, 2, 4, 5, 6.
#     2.    Use the insert() method to add the number 3 between 2 and 4.
#     3.    Print the list.
#     4.    Insert the number 0 at the beginning of the list.
#     5.    Print the final list of numbers.

numbers = [1, 2, 4, 5, 6]
numbers.insert(2, 3)
print(numbers)
numbers.insert(0, 0)
print(numbers)