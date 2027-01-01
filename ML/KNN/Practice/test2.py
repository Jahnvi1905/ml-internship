import numpy as np

home  = np.array([[10,20,30,40]])
jugnu = np.array([[1,2,3,4]])

# print(home.shape)
# print(jugnu.shape)

print(home - jugnu)
print(np.square(home-jugnu))
print(np.sum(np.square(home-jugnu)))