Belt = ["Mouse","Bag","Laptop","Phone","watch","Shoes","Book","Bottle"]

print("Slot 3:",Belt[3])

Product = "Bag"

if Product in Belt:
    print(Product,"found",Belt.index(Product))
else:
    print("Product Not found")

#update

Belt[6] = "TV"
 
if None not in Belt:
    print("belt is full")
else:
    print("belt is not full")


print("Updates Belt:",Belt)