from Dataset.iris_dataset import IrisDataset
from Model.Classification.knn_classification import KnnClassification

IRIS_DATA_PATH  = "Data"
queries=["Species == 'Iris-setosa' | Species == 'Iris-versicolor' | Species == 'Iris-virginica' "]
features=["SepalLengthCm","SepalWidthCm","PetalLengthCm","PetalWidthCm"]
labels=["Species"]

def main():
    (X_train, y_train), (X_test, y_test)=IrisDataset.load_data(IRIS_DATA_PATH,queries,features,labels,scale=True)
    # print("shape of train",X_train.shape)
    # print("shape of test",X_test.shape)
    # print("shape of train",y_train.shape)
    # print("shape of test",y_test.shape)
    
    k=10
    model = KnnClassification(n_neighbours=k)
    model.fit(X_train,y_train)
    model.pridict(X_test)

if __name__ == '__main__' :
    main()