Customer_name = input("Username: ")

shirt_price = 25.00
jeans_price = 45.00


qty_shirt = int(input("How many shirt do you want?"))
qty_jeans = int(input("How many jeans do you want?"))

total_shirt = shirt_price * qty_shirt
total_jeans = jeans_price * qty_jeans

subtotal = total_shirt + total_jeans
discount = subtotal * 0.10

final_total = subtotal - discount

print(Customer_name,"", "your order", subtotal, "and", discount, "discount applied, your final total is:",
       final_total, 
       "Please use the appropriate payment method!")