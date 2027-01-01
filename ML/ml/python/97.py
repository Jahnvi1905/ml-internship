from os import path
f1=input("enter source file name ")
f2=input("enter the file name ")
fs=open(f1,"r")
fd=open(f2,"w")
for line in fs:
    fd.write(line)
print("file copid..")
fs.close()
fd.close()