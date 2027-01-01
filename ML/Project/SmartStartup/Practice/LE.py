from sklearn.preprocessing import LabelEncoder

labels = ["Cat","Dog","Dog","Cat","Chakli"]

le = LabelEncoder()

encoded = le.fit_transform(labels)
print(encoded)

print(le.inverse_transform(encoded))