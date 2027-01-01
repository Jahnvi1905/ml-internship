pirce=[20,30,40,50,60]
item=["chess","paneer","roll","burger","dal-rice"]
x=zip(pirce,item)
# print(list(x))
# for i,(a,b) in enumerate(zip(pirce,item)):
#     print(i+1,a,b)
money , food=zip(*x)
print("moner of food : ",money)
print("food : ",food)
