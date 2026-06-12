# Online Shopping Receipt

product = input("Enter product name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

discount = total * 0.10
final_bill = total - discount

print("--Receipt--")
print("Product:", product)
print("Total:", total)
print("Discount:", discount)
print("Final Bill:", final_bill)