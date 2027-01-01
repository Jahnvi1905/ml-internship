a=["chess","paneer","dal"]
b=["burger","roll","rice"]
x=zip(a,b)
# print(set(x))
# for a,b in zip(a,b):
#     print(a,b)
for i,(a,b) in enumerate(zip(a,b)):
    print(i+1,a,b)       
