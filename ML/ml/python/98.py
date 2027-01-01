a=["virat","modi","vikas","prem","vishal","putin","binod"]
from os import path
f1=open("name.txt","w")
for n in a:
    f1.write(n +"\n")
f1.close()
f1=open("name.txt","r")
for name in f1:
    print(name)