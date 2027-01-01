# mylist=[20,30,40,50,60]
# mytupple=(20,30,40,50,60)
# myset={20,30,40,50,60}
pirce=[20,30,40,60,50]
item=["chess","paneer","roll","burger","dal-rice"]
x=zip(pirce,item)
# money , food = zip(*sorted(zip(pirce,item)))
# print("moner of food : ",money)
# print("food : ",food)
food , money  = (set(t) for t in zip(*sorted(zip(item,pirce))))
print("moner of food : ",money)
print("food : ",food)