lucky_number = [4, 2, 15, 16, 3, 42]
friends = ["Kevin", "Karen", "Jim", "Oscar", "Toby"]
# Returns the data inside 2 or more variables together
friends.extend(lucky_number)
# Places the object at the index position
friends.insert(2, "Mike")
friends2 = friends.copy()
print(friends2)

# Removes the last data in the variable
friends.pop()
# Sorts the data inside a variable from ascending to descending order
lucky_number.sort()
# Opposite of the sort function, sorts values inside the variable from descending to ascending order
lucky_number.reverse()
print(friends)
# Returns the index of the value in the variable
print(friends.index("Mike"))
# Returns the number of times the value occurs in the variable
print(friends.count("Karen"))
print(lucky_number)
