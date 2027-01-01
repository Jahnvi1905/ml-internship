import pandas as pd
from sklearn.metrics import accuracy_score
import numpy as np 

class KnnClassification:
    def __init__(self,n_neighbours):
        # print(n_neighbours)
        self.n_neighbours = n_neighbours
        # print("Knn = ",n_neighbours)

        self.X = None
        self.y = None

    def fit(self,X,y):
        # print("X shape",X.shape)
        # print("y shape",y.shape)

        self.X = X
        self.y = y

        # print(self.X.shape)
        # print(self.y.shape)

    def pridict(self,X_test):
        # print(X_test.shape)
        for test_X in X_test[:1] : ##38 time
            dist_array = []
            for train_X in self.X : ##112 time
                  dist =  np.sum(np.square(test_X - train_X)) 
                  dist_array.append(dist)
            print("Length = ",len(dist_array))
            list.sort(dist_array)
            print(self.y.values.shape)
            temp_y = self.y.values.reshape(self.y.values.shape[0])
            print(temp_y.shape)

            # print(dist_array[:self.n_neighbours])


        