import pandas as pd
data={"name": ["prem","purvik","jay","jainam","rdm","anna"],
      "age":[40,60,100,101,40,38],
      "city":["godhra","vadodara","vadodara","vadodara","vadodara","vadodara"],
      "score":[100,101,99,90,90,90]}
df=pd.DataFrame(data)
print(df.shape)