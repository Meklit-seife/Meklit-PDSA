# 1. Create
person = {"name": "Sam", "age": 20, "country": "Italy"}
print(person)                  # {'name': 'Sam', 'age': 20, 'country': 'Italy'}
# 2. Access by key
print(person["name"])          # Sam

# 3. Add a new pair
person["role"] = "analyst"
print(person)
# 4. Update a value
person["age"] = 21

# 5. Remove with pop()
removed = person.pop("role")
print(removed)                 # analyst

# 6. Check a key
print("age" in person)         # True
print("Sam" in person)         # False (in checks keys, not values)

# 7. Get safely,  without get if we try to access it will raise keyerror 
print(person.get("email", "Not found"))   # Not found
print(person)