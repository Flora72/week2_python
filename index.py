# create an empty list my_list 
my_list = []

# append elements
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# insert 15 at index 1 (position 2) 
my_list.insert(1, 15)

# extend with another list 
my_list.extend([50, 60, 70])

# remove the last element
my_list.pop()

# sort -> ascending order
my_list.sort()

# find and print index of 30 in my_list 
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)
