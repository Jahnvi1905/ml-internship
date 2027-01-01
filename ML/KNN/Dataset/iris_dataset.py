import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

class IrisDataset:
    def load_data(dir_path,queries=[],fetures=[],labels=[],scale=False,test_size=0.25):
        # print(dir_path  )
        file_path= dir_path + "/Iris.csv"
        df=pd.read_csv(file_path)
        df=df.fillna(0.0)
        #nan values replace with 0.0
        # print(df.shape)
        # print(df.head())
        # print(df)
        # print(queries)
        for query in queries:
            df=df.query(query)
            # print(df.head())
        X=df[fetures]#have feature values
        y=df[labels]#have label values
        # print(X.shape)#150,4
        # print(y.shape)#150,1
        # print(df)
        # print(df.shape)#100,6

        if scale:
            scaler = MinMaxScaler()
            X=scaler.fit_transform(X)
            
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)
        return (X_train, y_train), (X_test, y_test)