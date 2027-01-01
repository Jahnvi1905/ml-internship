a=["chess","paneer","dal"]
b=["burger","roll","rice"]
x=zip(a,b)

for i,(a,b) in enumerate(zip(a,b)): 
    print(i+1,a,b)       
# unzip 
topings , base = zip(*x)
print("topings are ",topings)
print("base are ",base)