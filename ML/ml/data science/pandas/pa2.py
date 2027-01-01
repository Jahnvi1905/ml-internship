# what is dataframe
# a dataframe in pandas is a two dimensional data str,like two 2d aaray 
import pandas as pa
df = pa.DataFrame({'name ':['jay','rdm','prem'],'age' : [25,36,47],'gender ': ['male','male','male']})
print(df)
# df = pa.DataFrame({'name ':['jay','rdm','prem'],'age' : [25,36,47],'gender ': ['male','male','male']}, 
#                    index=['A','B','C'])
# print(df)
print(df.to_string(index=False))