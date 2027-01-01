import numpy as np
a = ["Cheese","Paneer","Dal"]
b = ["Burger","Roll","Rice"]

x=zip(a,b)
print(list(x))

topings,base = zip(*x)
print("Topings are :",topings)
print("Base :",base)
