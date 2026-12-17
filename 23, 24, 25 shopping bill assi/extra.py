name = input("Enter product name: ")
p = float(input("Enter price per item: "))
q = int(input("Enter quantity: "))
d = float(input("Enter discount percentage: "))
sub = p * q
dis = sub * d  
fin = sub - dis
paid = float(input("Enter amount paid: "))
chg = paid - fin

print("\n=== SHOPPING RECEIPT ===")
print("Product:", name)
print("Price per item:", p, "MMK")
print("Quantity:", q)
print("Subtotal:", sub, "MMK")
print("Disount:", dis, "MMK")
print("Final price:", fin, "MMK")
print("Amount paid:", paid, "MMK")
print("Change:", chg, "MMK")
print("========================")
