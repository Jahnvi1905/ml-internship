pirce=[20,30,40,50,60]
item=["chess","paneer","roll","burger","dal-rice"]
x=zip(pirce,item)
for i,(a,b) in enumerate(zip(pirce,item)):
    print(i+1,a,b)