"""Exercise 3: a list can hold values of different types."""

my_mixed_type_list = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]

# Note the last two items: 45 is an int, while "45" is a str.
for item in my_mixed_type_list:
    print(f"{item} is of the data type {type(item)}")
