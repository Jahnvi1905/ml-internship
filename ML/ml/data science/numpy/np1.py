a=[10,20,30,40,50]
b=[11,22,33,44,55]
print(type(a))
# x=[]
# for i in range(len(a)):
#     x.append(a[i]+b[i])
x=[a[i] + b[i]for i in range(len(a))]
print(x)