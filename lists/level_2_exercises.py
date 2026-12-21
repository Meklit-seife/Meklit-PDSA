#List Manipulation
#Combine two lists without using a loop.
#concatnation
list1 = [10, 20, 30]
list2 = [40, 50, 60]
combined = list1 + list2
print(combined)
[10, 20, 30,40,50]
#Explain the difference between append() and extend(). append add it as it is as a list but extend 
#just combine the stuff inside not as a list like adding bag of oranges with a bag to another bag and without
list1=[10, 20, 30]
list1.append([ 40,50])
print(list1)
[10, 20, 30, [40, 50]]
list1=[10, 20, 30]
list1.extend([ 40,50])
print(list1)
list1=[10, 20, 30,40,50]
#Reverse a list without using reverse()
#concept is slicing the general form is start:stop:step so if we use just -1 for step it reverse the whole thing
numbers=[10, 20, 30,40,50]
reversed_numbers = numbers[::-1]
print(reversed_numbers)
#Sort a list in ascending and descending order.
numbers=[10, 20, 30,40,50]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)
#Demonstrate the difference between sort() and sorted()
numbers = [30, 10, 20]
new_numbers = sorted(numbers)
print(numbers)
print(new_numbers)
numbers.sort()
print(numbers)
[30, 10, 20]
[10, 20, 30]
[10, 20, 30]
#Count how many times a particular element appears.
numbers = [10, 20, 10, 30, 10, 40]
result = numbers.count(10)
print(result)
#Find the index of a particular element and handle the case where it does not exist.
numbers = [10, 20, 30, 40, 50]
target = 30
if target in numbers:
    print(numbers.index(target))
else:
    print("Element not found")
#Remove every occurrence of a particular element from a list.
numbers = [10, 20, 10, 30, 10, 40]
while 10 in numbers:
    numbers.remove(10)
print(numbers)
#Remove duplicate elements while preserving their original order, without using a set
numbers = [10, 20, 10, 30, 20, 40]
unique_numbers = []
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)
print(unique_numbers)
#Copy a list and demonstrate the difference between assignment and copy().
original = [10, 20, 30]
assigned = original
copied = original.copy()
assigned.append(40)
copied.append(50)

print(original)
print(assigned)
print(copied)
[10, 20, 30, 40]
[10, 20, 30, 40]
[10, 20, 30, 50]
