#create a list 
numbers = [10, 20, 30, 40, 50]
print(numbers)
#Create an empty list and add five elements using append().
numbers=[]
numbers.append[2]
numbers.append[35]
print(numbers)
#Print the first and last elements of a list,  #indexing
numbers[23,45,65,77]
print(numbers[0])
print(numbers[-1])
#Replace the second element of a list with 100   
#concept is mutability how  we can change lists after creating them
numbers[23,45,65,77]
numbers[1]=100
print(numbers)
#Find the length of a list without manually counting its elements.
#concept is how the built in len() function help us count how many elements are inside collection
numbers[23,45,65,77]
print(len(numbers))
#Check whether 80 exists in a list of network ports.
#concept is use of in operator to check the value existing inside a collection 
ports = [21, 22, 80, 443, 8080]
if 80 in ports:
    print("Port 80 exists")
else:
    print("Port 80 does not exist")
#Insert an element at the third position of a list. 
#concept insert(index,value)
numbers[23,45,65,77]
numbers.insert(2,34)
print(numbers)
#Remove a specific element using remove() if the value isnt there it will cause value error
#so we can use in operator to check whether the vlaue exists in the first place
numbers = [10, 20, 30, 40, 50]
numbers.remove(30)
print(numbers)
#Remove and print the last element using pop()
numbers = [10, 20, 30, 40, 50]
removed_number = numbers.pop()
print(removed_number)
print(numbers)
