import numpy as np
from copy import deepcopy

class KmeansClustering:
    def __init__(self,k):
        self.k=k
        self.error=np.inf
        self.X=None
        self.centroids=None
        self.clusters=None
        
       
    def fit(self, X,max_itr=20,error_margin=0.001):
        # print("shape of X_train",X.shape)           ## (112, 4)
        self.X = X
        self.initilize_centroids()
        self.assign_clusters()
        i = 0
        while i <= max_itr and self.error > error_margin:
            self.assign_clusters()
            self.realign_clentroids()
            i += 1
        
    def assign_clusters(self):

        distance = np.zeros((self.X.shape[0], self.k))

        for i in range(self.k):

            centroid = self.centroids[i, :]   # 1×4

        # Euclidean distance
            distance[:, i] = np.sum(np.square(self.X - centroid), axis=1)

        # nearest centroid
        # self.clusters = np.argmin(distance, axis=1)

        # print("Clusters:")
        # print(self.clusters[:10])
        #X.shape = (112,4)
        # centroids.shape = (3 , 4)
        #centroid.shpae = (1,4)
        # distance.shape = (112 , 3)
        self.clusters = np.argmin(distance, axis=1)
    
    def realign_clentroids(self):
        centroids_old = deepcopy(self.centroids) ##Nx1
        for i in range(self.k):
            self.centroids[i,:] = np.mean(self.X[self.clusters == i],axis=0)
        self.error = np.average(np.square(self.centroids-centroids_old))

              
    def initilize_centroids(self):
        # print(self.X[:3])
        indices = np.random.randint(self.X.shape[0],size=self.k)
        # print(indices)
        self.centroids = self.X[indices,:]
        # print(self.centroids)
        '''
            X.shape ==> N(rows) x F(features)
            centrioid.shape ==> K x F
            K is a number of centroids  

        '''
        