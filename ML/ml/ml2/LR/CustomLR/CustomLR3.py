import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data=np.genfromtxt("data/data.csv",delimiter=',')
# print(data)
# print(data.shape)

X= data[:,[0]]
# print(X)
# print(X.shape)

y= data[:,1]
# print(y)
# print(y.shape)

plt.scatter(X, y,color="black")
plt.xlabel("HOURS",color="green",fontsize="20")
plt.ylabel("MARKS",color="red",fontsize="20")
plt.title("Student Data : Expected marks vs Hours of study")

plt.show()

## HYPER PARAMETER
learning_rate=0.00008
max_itr=1000

# Training Model
def h(X,m,b):
    # print("m= ",m)
    # print("b= ",b)
    return m*X+b
def gradient(X,y,m,b):
    y_hat=h(X,m,b)
    # print(y_hat)
    dm=np.average((y_hat-y)*X)
    db=np.average(y_hat-y)
    # print(dm,db)
    return dm,db
def loss(X,y,m,b):
    y_hat=h(X,m,b)
    return np.average(np.square(y-y_hat))
def gradient_descent(X,y,learning_rate,max_itr):
    m=0
    b=0
    losss=[]
    for i in range(max_itr):
        dm,db=gradient(X,y,m,b)
        m-=learning_rate*dm
        b-=learning_rate*db
        # print("m= ",m)
        # print("b= ",b)
        loss_value=loss(X,y,m,b)
        # print("loss_value =",loss_value)
        losss.append(loss_value)
    return m,b,losss
m,b,losss=gradient_descent(X,y,learning_rate,max_itr)
print("m=,b=",m,b)
# print("losss",losss)
plt.plot(losss)
plt.title("Losss",fontsize=20)
plt.xlabel("Number of ITR",fontsize=12)
plt.ylabel("loss",fontsize=12)
plt.show()
