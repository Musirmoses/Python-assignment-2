# Create an empty list called my_list
my_list = []

# Append elements 10, 20, 30, 40 to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Insert the value 15 at the second position (index 1)
my_list.insert(1, 15)

# Extend my_list with another list [50, 60, 70]
my_list.extend([50, 60, 70])

# Remove the last element from my_list
my_list.pop()

# Sort my_list in ascending order
my_list.sort()

# Find the index of the value 30 in my_list and print it
index_30 = my_list.index(30)
print("Index of value 30:", index_30)


# Print the final state of my_list for verification
print("Final my_list:", my_list)
# Print the length of my_list
print("Length of my_list:", len(my_list))
# Print the contents of my_list
print("Contents of my_list:", my_list)

