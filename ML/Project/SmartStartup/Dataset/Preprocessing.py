##create method load_and_preprocess()
##call it from app.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

class DataPreprocessing:

    def load_and_preprocess():
        # Load dataset
        df = pd.read_csv("Data/startup_dataset.csv")

        ##Print first 3 records of IndustryType, FounderEducation, ProductStage. Then apply LabelEncoer on same three features and again print their first 3 records.
        print(df[["IndustryType","FounderEducation","ProductStage"]].head(3))
        le= LabelEncoder()
        df["IndustryType"] = le.fit_transform(df["IndustryType"])
        df["FounderEducation"] = le.fit_transform(df["FounderEducation"])
        df["ProductStage"] = le.fit_transform(df["ProductStage"])
        print(df[["IndustryType","FounderEducation","ProductStage"]].head(3))


        X = df.drop("StartupSuccess",axis=1)
        y = df["StartupSuccess"]

        X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.20,random_state=42)
        return X_train,X_test,y_train,y_test
    
    