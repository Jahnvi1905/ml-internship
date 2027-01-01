# #Create a file “Knn_model.py” in Models folder in Knn_model.py create class “KnnModel”
# # in it create method train_knn(). Create KNeighboursClassifier model in Knn_model.py , train your model, find accuracy of model on test data and return model to app.py
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.metrics import accuracy_score
# import pickle
# import json
# class KnnModel:
#     def train_knn(X_train, y_train, X_test, y_test):
#         model = KNeighborsClassifier(n_neighbors=5)
#         model.fit(X_train, y_train)
#         y_pred = model.predict(X_test)
#         y_train_pred = model.predict(X_train)
#         train_accuracy = accuracy_score(y_train,y_train_pred)
#         print("KNN Train Accuracy",train_accuracy)
#         test_accuracy = accuracy_score(y_test, y_pred)
#         print("KNN test Accuracy:", test_accuracy)

#         pickle.dump(model,open("Models/Knn_model.pkl","wb"))
        
#         return model

#Create a file “Knn_model.py” in Models folder in Knn_model.py create class “KnnModel”
# in it create method train_knn(). Create KNeighboursClassifier model in Knn_model.py , train your model, find accuracy of model on test data and return model to app.py
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import pickle
import json
class KnnModel:
    def train_knn(X_train, y_train, X_test, y_test):
        model = KNeighborsClassifier(n_neighbors=5)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        y_pred_train = model.predict(X_train)
        train_accuracy = accuracy_score(y_train, y_pred_train)
        test_accuracy = accuracy_score(y_test, y_pred)
        print("KNN Train Accuracy:", train_accuracy)
        print("KNN Test Accuracy:", test_accuracy)
        pickle.dump(model, open("knn_model.pkl", "wb"))
        metrics={
            "train_accuracy":train_accuracy,
            "test_accuracy":test_accuracy
        }
        with open("Models/knn_metrics.json", "w") as f:
            json.dump(metrics, f)
        #wb=>write in binary format
        return model