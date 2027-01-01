# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score
# import pickle
# class RandomForestModel:
#     def train_random_forest(X_train, y_train, X_test, y_test):
#         model = RandomForestClassifier(n_estimators=100, random_state=42)
#         model.fit(X_train, y_train)
#         y_pred = model.predict(X_test)
#         y_pred_train = model.predict(X_train)
#         train_accuracy = accuracy_score(y_train,y_pred_train)
#         test_accuracy = accuracy_score(y_test, y_pred)
#         print("Random forest Train Accuracy",train_accuracy)
#         print("Random Forest test Accuracy:", test_accuracy)
#         pickle.dump(model, open("Models/randomForest_model.pkl", "wb"))
#         return model
    
#random forest model
# from sklearn.linear_model import RandomForestClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle
import json
class RandomForestModel:
    def train_random_forest(X_train, y_train, X_test, y_test):
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        y_pred_train = model.predict(X_train)
        train_accuracy = accuracy_score(y_train, y_pred_train)
        test_accuracy = accuracy_score(y_test, y_pred)
        print("Random forest Train Accuracy",train_accuracy)
        print("Random forest Test Accuracy",test_accuracy)
        pickle.dump(model, open("random_forest_model.pkl", "wb"))
        metrics={
            "train_accuracy": train_accuracy,
            "test_accuracy": test_accuracy
        }
        with open("Models/rf_metrics.json", "w") as f:
            json.dump(metrics, f)
        return model