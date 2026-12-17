product_name = input("Enter product name: ")
price_per_item = float(input("Enter price per item: "))
quantity = int(input("Enter quantity: "))
discount_percentage = float(input("Enter discount percentage: "))

subtotal = price_per_item * quantity
discount_amount = subtotal * (discount_percentage / 100)
final_price = subtotal - discount_amount
#let price of 1 book(price_per_item) = 1000
#let discount for one book = 5%
#total quatity of book = 5
#total price(subtotal)= 1000*5 = 5000
#discount_amount for one= 5/100 = 0.05
#discount_amount(for 5 books) = 5000* 0.05 = 250
#final_price = 5000-250 = 4750

print("\n=== SHOPPING BILL CALCULATOR ===")  
print("Product:", product_name)
print("Price per item:", price_per_item, "MMK")
print("Quantity:", quantity)
print("Subtotal:", subtotal, "MMK")
print("Discount:", discount_amount, "MMK")
print("Final price:", final_price, "MMK")
print("================================")

print("\n=== SHOPPING RECEIPT ===")
print("Product:", product_name)
print("Price per item:", price_per_item, "MMK")
print("Quantity:", quantity)
print("Subtotal:", subtotal, "MMK")
print("Discount:", discount_amount, "MMK")
print("Final price:", final_price, "MMK")
print("========================")
