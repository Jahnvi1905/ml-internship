import numpy as np

price = [10,20,30,40,50]
item = ["Butter","Milk","Bread","Eggs","Cheese"]

# zip function
# x = list(zip(price, item))   # Convert to list immediately
# print(x)

# unzip

money, foods =(list(t) for t in zip(*sorted(zip(price, item))))  # Sort by price and unzip
# price, item = zip(*x)
print("Price :", price)
print("Item :", item)