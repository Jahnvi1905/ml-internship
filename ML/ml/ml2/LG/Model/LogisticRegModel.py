import pandas as pd
import numpy as np
class LogisiticRegression:
    def __init__(self,learning_rate,max_iteration):
        # print("hello")
        self.learning_rate=learning_rate
        self.max_iteration=max_iteration
        self.theta=None
        # print("Learning_rate",self.learning_rate)
        # print("Max iteration",self.max_iteration)
    def fit(self,X,y):
        # print("X shape",X.shape)
        # print("y shape",y.shape)
        self.inilize_theta(X)
        Dtheta=self.cal_grad(X,y)
    def inilize_theta(self,X):
        # print(X.shape)#(75,2)
        # print(X.shape[1])#(2)
        n_features=X.shape[1]+1
        # print(n_features)#(3)
        self.theta=np.zeros((X.shape[1]+1,1))
        # print(self.theta.shape)
        # print(self.theta)#(3,1)
    def cal_grad(self,X,y):
        # print(X.shape)
        # print(y.shape)
        # print(X[:5])
        y_pred=self.pred_probability(X[:1])
    def pred_probability(self,X):
        tempX=self.add_ones(X)
        z=np.matmul(tempX,self.theta)
        # print(z.shape)##(75,1)
        # print(z)
        return self.sigmoid(z)
    def sigmoid(self,z):
        return np.exp(z)/(1+np.exp(z))
    def add_ones(self,X):
        tempX = np.ones(shape=(X.shape[0],X.shape[1]+1))
        # print(tempX.shape)
        # print(tempX)(1,3)
        tempX[:,0:X.shape[1]]=X
        # print(tempX)
        return tempX
        

        
