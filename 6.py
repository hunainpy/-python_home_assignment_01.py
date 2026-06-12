#Smart Username Creator
first_name = input("First name: ")
last_name = input("Last name: ")
year = input("Birth year: ")

username = first_name + last_name + year
username = username.lower()

print("Username:", username)