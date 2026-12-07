total = 0
choice = True

while choice:
  qty_A = int(input("How many item do u want to buy of type A(Soap) "))
  qty_B = int(input("How many item do u want to buy of type B(Shampoo) "))
  qty_C = int(input("How many item do u want to buy of type C(Sugar) "))

  price_A = 40
  price_B = 15
  price_C = 40

  total_amount = (qty_A * price_A) + (qty_B * price_B) + (qty_C * price_C)

  print("===================================Bill===================================")
  print("Item Name\t\tPrice\t\tQuantity\t\tAmount")
  print(f"Soap\t\t\t{price_A}\t\t{qty_A}\t\t\t{qty_A*price_A}")
  print(f"Shampoo\t\t\t{price_B}\t\t{qty_B}\t\t\t{qty_B*price_B}")
  print(f"Sugar\t\t\t{price_C}\t\t{qty_C}\t\t\t{qty_C*price_C}")
  print("==========================================================================")

  print("Total amount is", total_amount)
  total = total + total_amount

  choice = bool(int(input("Enter 0 for exit and 1 for continue: ")))


gst_amount = (total*12)/100
final_amount = total + gst_amount
print("Amount with gst is", final_amount, "and without gst is", total)
print("Thank you for shopping with us. Visit again!")