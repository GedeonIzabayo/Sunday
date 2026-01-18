#AI HELPED WITH IF STATEMENT

items = int(input("Enter number of items: "))
price = float(input("Enter price per item: "))
discount_percent = float(input("Enter discount percentage: "))

total = items * price
discount_value = (discount_percent / 100) * total
final_price = total - discount_value

if final_price < 10000:
    category = "Cheap"
elif final_price <= 40000:
    category = "Normal"
else:
    category = "Expensive"

print("Total price:", total)
print("Discount value:", discount_value)
print("Final price:", final_price)
print("Category:", category)