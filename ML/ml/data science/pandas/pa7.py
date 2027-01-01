import pandas as pd

data = {
    "Name": ["Prem", "Jay", "Jainam", "Purvik", "Jahnvl", "Ruchhl"],
    "Age": [25, None, 35, None, 45, None],
    "City": ["New York", "Paris", None, "Berlin", "Tokyo", None]
}

df = pd.DataFrame(data)
print(df)
# find rows with missing value
print(df[df.isnull().any(axis=1)])
# axis=1 means colums of data frame