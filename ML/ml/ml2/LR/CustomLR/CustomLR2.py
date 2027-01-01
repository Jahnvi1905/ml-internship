import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn import pr

#Load features
X = np.array([8,10,11,14,5])
#Load labels
y = np.array([4,2,21,31,23])

# print(data)
# print(data.shape)

# X= [:,[0]]
# print(X)
# print(X.shape)

# y= [:,1]
# print(y)
# print(y.shape)

plt.scatter(X, y,color="black")
plt.xlabel("HOURS",color="green",fontsize="20")
plt.ylabel("MARKS",color="red",fontsize="20")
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
    for i in range(max_itr):
        dm,db=gradient(X,y,m,b)
        m-=learning_rate*dm
        b-=learning_rate*db
        # print("m= ",m)
        # print("b= ",b)
        loss_value=loss(X,y,m,b)
        print("loss_value =",loss_value)
    return m,b
m,b=gradient_descent(X,y,learning_rate,max_itr)
print("m=,b=",m,b)
