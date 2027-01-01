# w.a.p prime or not 
a=int(input("enter the number"))
flag=0           
# flag == 0 prime number  
for i in range(2,a):
    if a%i==0:
        flag = 1
        break
    else:
        # flag =0 if the value of flag is 0 than if in the else
        pass
if flag==0:
    print("number is prime")
else:
    print("number is composite")