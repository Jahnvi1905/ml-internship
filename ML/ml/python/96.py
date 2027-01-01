from os import path
fna=input("enter the file name : ")
if path.exists(fna):
    fp=open(fna,"r")
    for line in fp:
        print(line,end="")
else:
    print("file nathi .....")