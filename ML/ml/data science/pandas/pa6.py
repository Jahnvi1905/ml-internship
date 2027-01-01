import pandas as pd
data={
    "Department":["HR","IT","Finace","HR","Finace","HR"],
    "Employee":["jay","prem","eva","bob","frank","allice"],
    "Salary":[50000,40000,40000,40000,400000,300000]
}
df=pd.DataFrame(data)
print(df)
print(df["Salary"])
print(df["Salary"].mean())
print(df.groupby("Department")["Salary"].mean())
print(df[df["Department"]=="IT"]["Salary"].max())
