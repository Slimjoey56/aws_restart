"""Exercise 5: if / elif / else for a simple post office assistant."""

# .strip().lower() makes the answers tolerant of capitals and stray spaces.
user_reply = input("Do you need to ship a package? (Enter yes or no) ").strip().lower()
if user_reply == "yes":
    print("We can help you ship that package!")
else:
    print("Please come back when you need to ship a package. Thank you.")

user_reply = input(
    "Would you like to buy stamps, buy an envelope, or make a copy? "
    "(Enter stamps, envelope, or copy) "
).strip().lower()

if user_reply == "stamps":
    print("We have many stamp designs to choose from.")
elif user_reply == "envelope":
    print("We have many envelope sizes to choose from.")
elif user_reply == "copy":
    copies = input("How many copies would you like? (Enter a number) ")
    print(f"Here are {copies} copies.")
else:
    print("Thank you, please come again.")
