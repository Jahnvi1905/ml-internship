import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pickle 
import json


class LogisticModel:
    def train_logistic(X_train, y_train, X_test, y_test):
        print("---- Logistic Model Training ----")

        # print("X_train shape:", X_train.shape)
        # print("y_train shape:", y_train.shape)
        # print("X_test shape:", X_test.shape)
        # print("y_test shape:", y_test.shape)

        # (Next step later: actual model training)
        #Create LogiticRegression model in Logistic_model.py , train your model, find accuracy of model on test data and return model to app.py
        model = LogisticRegression(max_iter=1000)
        model.fit(X_train, y_train)
        prediction = model.predict(X_test)

        y_pred_train = model.predict(X_train)
        train_accuracy = accuracy_score(y_train,y_pred_train)
        print("Logistic Regression Train Accuracy",train_accuracy)
        test_accuracy = accuracy_score(y_test, prediction)
        print("Logistic Regression test Accuracy:", test_accuracy)

        ##Saving the models
        pickle.dump(model,open("Models/logistic_model.pkl","wb"))

        ##save in json format matirx and coefficients
        metrics = {
            "train_accuracy": train_accuracy,
            "test_accuracy": test_accuracy
        }
        with open("Models/logistic_metrics.json", "w") as f:
            json.dump(metrics, f)
        return model

