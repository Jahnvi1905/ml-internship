import numpy as np
from  dataset.iris_dataset import IrisDataset
from model.Classification.knn_classification import KNN_Classification
from sklearn.neighbors._regression import KNeighborsRegressor 
from sklearn import linear_model
IRIS_DIR_PATH = "Data"
queries = ["Species == 'Iris-setosa' | Species == 'Iris-versicolor' | Species == 'Iris-virginica'"]
features=["SepalLengthCm","SepalWidthCm","PetalLengthCm","PetalWidthCm"]
labels=["Species"]

def main():
    # IrisDataset.load_data(IRIS_DIR_PATH,queries,features,labels,scale=True)
    (X_train,y_train),(X_test,y_test)=IrisDataset.load_data(IRIS_DIR_PATH,queries,features,labels,scale=True)
    # print("X_train : ",X_train.shape)           ## (112, 4)
    # print("y_train : ",y_train.shape)           ## (112, 1)
    # print("X_test : ",X_test.shape)             ## (38, 4)
    # print("y_test : ",y_test.shape)             ## (38, 1)
    
    # k=3
    # model= KNN_Classification(n_neighbours=k)
    
    # model.fit(X_train,y_train)
    # y_pred=model.predict(X_test)
    
    print("my KNN model")
    # print("K = ",k)
    k=5
    model=KNN_Classification(n_neighbours=k)
    model.fit(X_train,y_train)
    y_pred = model.predict(X_test)
    # print("Predicted labels:", y_pred)
    print("training score...")
    y_pred_train=model.predict(X_train)
    print(model.accuracy(y_train,y_pred_train))
    print("testing score...")
    y_pred_test=model.predict(X_test)
    print(model.accuracy(y_test,y_pred_test))
    print("Accuracy on Testing Data : ",model.accuracy(y_test,y_pred))
    print("Accuracy on Training Data : ",model.accuracy(y_train,y_pred_train))   
     
    print("sklearn KNN model")
    model = KNeighborsRegressor(n_neighbors=5)
    model.fit(X_train, y_train) 
    print("training score...")
    y_pred_train=model.predict(X_train)
    print(model.score(X_train, y_pred_train))
    print("testing score...")
    y_pred_test=model.predict(X_test)
    print(model.score(X_test, y_pred_test))

    print("Linear Regression Model")
    model = linear_model.LinearRegression()
    model.fit(X_train, y_train) 
    print("training score...")
    y_pred_train=model.predict(X_train)
    print(model.score(X_train, y_pred_train))
    print("testing score...")
    y_pred_test=model.predict(X_test)
    print(model.score(X_test, y_pred_test)) 


if __name__ =='__main__':
    main()