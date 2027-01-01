import pandas as pd
data={"name": ["prem","purvik","jay","jainam","rdm","anna"],
      "age":[40,60,100,101,40,38],
      "city":["godhra","vadodara","vadodara","vadodara","vadodara","vadodara"],
      "score":[100,101,99,90,90,90]}
df=pd.DataFrame(data)
# print(df)
# print(df.tail())
# print(df.head(3))
# print(df.tail(2))
# print((df[['name','city']]))
# print("age avg : ",df['age'].mean())
# print(df[df['age']>20])
# print(df[df["city"].isin(["godhra","vadodara"])])
# print(df.sort_values("age")) 
# print(df.sort_values("score",ascending=False))
df["passed"]=df["score"]>=90
print(df)

