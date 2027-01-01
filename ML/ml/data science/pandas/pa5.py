# what is csv files?
# ==>  A CSV (COMMA SEPERATED VALUES) file is a text file that has specific format ehich allow data to be saved in a table structure forma
import pandas as pd
# df=pd.read_csv("D:\ml\data science\pandas\dataset\mydata.csv")
df=pd.read_csv('dataset\\mydata.csv')
print(df.to_string())
print(df.loc[[0,1,2,3,4]])


