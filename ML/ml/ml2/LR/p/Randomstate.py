import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from sklearn import datasets,linear_model
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
data=list(range(1,11))
print("Data:",data)
# for i in range(1,11):
#     Data.append(i)
# print(Data)
# No random state
train,test = train_test_split(data, test_size=0.3)
# Spilitting with Random State 10
train_10, test_10 = train_test_split(data, test_size=0.3, random_state=10)
# Spilitting with Random State 42
train_42, test_42 = train_test_split(data, test_size=0.3, random_state=42)
print("NO Random StateTrain: ", train)
print("NO Random State Test: ", test)
print("Train with Random State 10: ",train_10)
print("Test with Random State 10: ",test_10)
print("Train with Random State 42: ",train_42)
print("Test with Random State 42: ",test_42)

# No random state
train,test = train_test_split(data, test_size=0.3)
# Spilitting with Random State 10
train_10, test_10 = train_test_split(data, test_size=0.3, random_state=10)
# Spilitting with Random State 42
train_42, test_42 = train_test_split(data, test_size=0.3, random_state=42)
print("NO Random StateTrain: ", train)
print("NO Random State Test: ", test)
print("Train with Random State 10: ",train_10)
print("Test with Random State 10: ",test_10)
print("Train with Random State 42: ",train_42)
print("Test with Random State 42: ",test_42)

# No random state
train,test = train_test_split(data, test_size=0.3)
# Spilitting with Random State 10
train_10, test_10 = train_test_split(data, test_size=0.3, random_state=10)
# Spilitting with Random State 42
train_42, test_42 = train_test_split(data, test_size=0.3, random_state=42)
print("NO Random StateTrain: ", train)
print("NO Random State Test: ", test)
print("Train with Random State 10: ",train_10)
print("Test with Random State 10: ",test_10)
print("Train with Random State 42: ",train_42)
print("Test with Random State 42: ",test_42)
