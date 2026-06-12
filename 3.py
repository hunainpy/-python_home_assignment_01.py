# Password Validation

password = input("Enter password: ")

length_check = len(password) >= 8
has_at_symbol = "@" in password

print("Length OK:", length_check)
print("Has @ symbol:", has_at_symbol)