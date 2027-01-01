# w.a.p to find max and min value for the list also ask user at run time
list=[]
x=int(input("enter the number"))
for i in range(x):
    a=int(input("enter the value"))
    list.append(a)
print(list)
max=list[0]
min=list[0]
for j in list:
    if j > max:
        max = j
    if j<min:
        min = j
print("max = ",max)
print("min = ",min) 
# print(list)

# list.sort()
# print(list)
# list.sort(reverse=True)
# print(list)