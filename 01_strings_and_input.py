"""Exercise 1: strings, concatenation, type() and reading user input."""

my_string = "This is a string."
print(my_string)
print(type(my_string))  # <class 'str'>

# str() converts the type object to text so it can be concatenated.
print(my_string + " is of the data type " + str(type(my_string)))

first_string = "water"
second_string = "fall"
third_string = first_string + second_string
print(third_string)  # waterfall

# input() always returns a string.
name = input("What is your name? ")
print(name)

color = input("What is your favorite color? ")
animal = input("What is your favorite animal? ")
print(f"{name}, you like a {color} {animal}!")
