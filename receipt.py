from pricing import after_discount, total

cart = [150, 50]
percent = 10

print("Cart total:  ", total(cart))
print("Discount:    ", f"{percent}%")
print("You pay:     ", after_discount(total(cart), percent))
