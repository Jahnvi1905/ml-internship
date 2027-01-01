from dataset.iris_dataset import IrisDataset
from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
import numpy as np
from Model.LogisticRegModel import LogisiticRegression

IRIS_DIR_PATH="data"
queries=["Species == 'Iris-setosa' | Species == 'Iris-versicolor' "]
features=["SepalLengthCm","SepalWidthCm"]
labels=["Species"]
def main():
    (X_train,y_train),(X_test,y_test)=IrisDataset.load_data(IRIS_DIR_PATH,queries,features,labels,scale=True)
    # print("shape of train",X_train.shape):(75,2)
    # print("shape of test",X_test.shape):(25,2)
    # print("shape of train",y_train.shape):(75,1)
    # print("shape of test",y_test.shape):(25,1)
    # lr_model= LogisticRegression()
    # lr_model.fit(X_train,y_train)
    # pred_y=lr_model.predict(X_test)
    # print("predict of species",pred_y)
    # print(pred_y.shape)(25,)
    # print(y_train[:5])
    model=LogisiticRegression(learning_rate=0.3,max_iteration=100)
    model.fit(X_train,y_train)
if __name__ == '__main__':
    main()
 
