##This file will train and save models

##read csv file and print first 5 records
import pandas as pd 
import numpy as np
from Dataset.Preprocessing import DataPreprocessing
from Models.Logistic_model import LogisticModel
from Models.Knn_model import KnnModel
from Models.RandomForest_model import RandomForestModel


df = pd.read_csv('Data/startup_dataset.csv')
# print(df.head())

def main():
    print("Data Loaded Successfully!")
    X_train,X_test,y_train,y_test= DataPreprocessing.load_and_preprocess()
    # print(X_train.shape)
    # print(X_test.shape)
    # print(y_train.shape)
    # print(y_test.shape)

    print("\n Training the logistic Regeression ")
    lrmodel = LogisticModel.train_logistic(X_train, y_train, X_test, y_test)

    print("\n Training the KNN model:")
    Knnmodel=KnnModel.train_knn(X_train, y_train, X_test, y_test)

    print("\n Training the Random Forest model:")
    Rfmodel=RandomForestModel.train_random_forest(X_train, y_train, X_test, y_test)
if __name__ == "__main__":
    main()

