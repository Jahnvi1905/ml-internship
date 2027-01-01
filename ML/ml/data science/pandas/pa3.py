import pandas as pd
data={'calories ':[420,303,402,678,687],
      'duration ':[50,60,70,80,90]}
# df=pd.DataFrame(data)
# print(df)
df=pd.DataFrame(data,index=['day 1','day 2','day 3','day 4','day 5'])
print(df.loc[['day 1','day 3','day 5']])
# print(df.loc[[0,2,4]]) # loc is location of record 