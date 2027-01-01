# w.a.p a login model and pass your username and password 
def login(username,password):
    if(username=="admin" and password=="1234"):
        print("welcome admin")
        return {"success" :True}
    else:
        return {"success":False,"message":"invalid credentials"}

username=input("enter the username")
password=input("enter the password")
x=login(username,password)
print(x)