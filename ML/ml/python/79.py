n1=int(input("enter the number"))
n2=int(input("enter the number"))
opr=input("enter the opr")
def calc(n1,n2,opr):

    if(opr=='+'):
        return n1+n2
    elif(opr=='-'):
        return n1-n2
    elif(opr=='*'):
        return n1*n2
    elif(opr=='/'):
        return n1/n2
    else:
         print("not allwed")
print(calc(n1,n2,opr))